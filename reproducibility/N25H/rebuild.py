"""Rebuild OPG N25H from pinned base A, two learned parameter files and local source.

Use CPython 3.13. The default produces the two new Docker layers, configs and
manifest, referencing the unchanged base by digest. No upload or evaluation.
"""

import argparse
import copy
import gzip
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path
from urllib import error, parse, request

ROOT = Path(__file__).resolve().parent
LOCK = json.loads((ROOT / "build.lock.json").read_bytes())
REPO = LOCK["repository"]
WEIGHTS = {"parent": "skills.npz", "policy": "extensions.npz"}
TOOL = "OPG-N25H-reproduction/1.0"


def require(result, message):
    if not result:
        raise ValueError(message)


def digest(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def check(data, expected, size=None):
    require(size is None or len(data) == size, f"size mismatch for {expected}")
    require(digest(data) == expected, f"SHA-256 mismatch for {expected}")
    return data


def encoded(obj):
    # Docker's Go JSON encoder escapes HTML-sensitive bytes in layer history.
    return (
        json.dumps(obj, separators=(",", ":"), ensure_ascii=False)
        .replace("&", r"\u0026")
        .replace(">", r"\u003e")
        .replace("<", r"\u003c")
        .encode()
    )


def write_atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(data)
    os.replace(f.name, path)


class HTTPSRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        require(parse.urlsplit(newurl).scheme == "https", "unsafe registry redirect")
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is not None:
            redirected.remove_header("Authorization")
        return redirected


class Hub:
    """Anonymous pull-only client. Never uses a local Docker login or writes tokens."""

    def __init__(self, cache, offline=False):
        self.cache = cache
        self.offline = offline
        self.opener = request.build_opener(HTTPSRedirect)
        self.token = None

    def get(self, kind, sha, size=None):
        require(re.fullmatch("sha256:[a-f0-9]{64}", sha), "invalid digest")
        cached = self.cache / sha[7:]
        if cached.exists():
            return check(cached.read_bytes(), sha, size)
        if self.offline:
            raise FileNotFoundError("Offline cache lacks " + sha)
        for attempt in range(2):
            try:
                if not self.token:
                    query = parse.urlencode(
                        {
                            "service": "registry.docker.io",
                            "scope": f"repository:{REPO}:pull",
                        }
                    )
                    with self.opener.open(
                        "https://auth.docker.io/token?" + query, timeout=25
                    ) as response:
                        self.token = json.load(response)["token"]
                req = request.Request(
                    f"https://registry-1.docker.io/v2/{REPO}/{kind}/{sha}",
                    headers={
                        "User-Agent": TOOL,
                        "Accept": "application/vnd.docker.distribution.manifest.v2+json",
                    },
                )
                req.add_unredirected_header("Authorization", "Bearer " + self.token)
                with self.opener.open(req, timeout=60) as response:
                    data = response.read((size or 1024 * 1024) + 1)
                check(data, sha, size)
                write_atomic(cached, data)
                return data
            except error.HTTPError as exc:
                if not attempt and exc.code == 401:
                    self.token = None
                    continue
                raise RuntimeError(
                    f"Registry returned HTTP {exc.code} for {sha}"
                ) from None
        raise RuntimeError("Registry access failed")


def parameters(stage, hub, weight_dir):
    # We use only the pinned parameter bytes. No code is imported from a layer.
    name = WEIGHTS[stage["name"]]
    rows = [r for r in stage["files"] if r.get("file") == name]
    require(len(rows) == 1, "invalid parameter inventory")
    if weight_dir is not None:
        return check((weight_dir / name).read_bytes(), rows[0]["sha256"])
    layer = stage["layer"]
    data = hub.get("blobs", layer["digest"], layer["size"])
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        members = [m for m in tf if m.name == rows[0]["path"]]
        require(
            len(members) == 1
            and members[0].isfile()
            and members[0].size < 32 * 1024**2,
            name,
        )
        return check(tf.extractfile(members[0]).read(), rows[0]["sha256"])


def tar_bytes(record, data):
    # USTAR metadata matches Go's archive/tar, including octal device fields.
    t = tarfile.TarInfo(record["path"])
    isdir = "file" not in record
    t.type = tarfile.DIRTYPE if isdir else tarfile.REGTYPE
    t.mode = 0o755 if isdir else 0o600
    t.mtime = record["time"]
    t.size = len(data)
    h = bytearray(t.tobuf(tarfile.USTAR_FORMAT))
    h[329:345] = b"0000000\0" * 2
    h[148:156] = b" " * 8
    h[148:156] = f"{sum(h):06o}\0 ".encode("ascii")
    return bytes(h) + data + b"\0" * (-len(data) % 512)


def read_sources(stage, weights):
    parts = []
    context = {}
    folder = stage["name"]
    for rec in stage["files"]:
        name = rec.get("file")
        data = b""
        if name:
            require(
                Path(name).name == name and rec["path"] == "opt/molmobot/" + name, name
            )
            if name == WEIGHTS[folder]:
                data = weights
            else:
                data = (ROOT / "src" / folder / name).read_bytes()
            check(data, rec["sha256"])
            context[name] = data
        parts.append(tar_bytes(rec, data))
    return b"".join(parts) + b"\0" * 1024, context


def build_stage(stage, base_manifest, base_config, weights):
    raw, files = read_sources(stage, weights)
    layer = gzip.compress(raw, compresslevel=6, mtime=0)
    require(
        digest(layer) == stage["layer"]["digest"],
        "Layer compression differs. Use CPython 3.13 with standard zlib.",
    )
    check(layer, stage["layer"]["digest"], stage["layer"]["size"])
    config = copy.deepcopy(base_config)
    config.pop(
        "container", None
    )  # Legacy intermediate build identifier is absent on COPY stages.
    parent = base_manifest["config"]["digest"]
    config["config"]["Image"] = parent
    command = [
        "/bin/sh",
        "-c",
        "#(nop) COPY multi:" + stage["copy"] + " in /opt/molmobot/ ",
    ]
    config["container_config"].update(Hostname="", Cmd=command, Image=parent)
    config["created"] = stage["at"]
    config["history"].append({"created": stage["at"], "created_by": " ".join(command)})
    config["rootfs"]["diff_ids"].append(digest(raw))
    cfg = check(encoded(config), stage["config"])
    manifest = copy.deepcopy(base_manifest)
    manifest["config"].update(digest=digest(cfg), size=len(cfg))
    manifest["layers"].append(
        {
            "mediaType": manifest["layers"][0]["mediaType"],
            "size": len(layer),
            "digest": digest(layer),
        }
    )
    check(encoded(manifest), stage["manifest"])
    return manifest, config, layer, files


def rebuild(output, hub, weight_dir=None):
    parent = hub.get("manifests", LOCK["base"])
    manifest = json.loads(parent)
    require(len(manifest["layers"]) == 47, "unexpected base")
    descriptor = manifest["config"]
    config = json.loads(hub.get("blobs", descriptor["digest"], descriptor["size"]))
    require(
        (config["os"], config["architecture"]) == ("linux", "amd64"), "wrong platform"
    )
    context = output / "context"
    context.mkdir(parents=True, exist_ok=False)
    write_atomic(
        context / "Dockerfile",
        check((ROOT / "Dockerfile").read_bytes(), LOCK["dockerfile"]),
    )
    write_atomic(output / "base.json", parent)
    runtime = {}
    for stage in LOCK["stages"]:
        w = parameters(stage, hub, weight_dir)
        manifest, config, blob, files = build_stage(stage, manifest, config, w)
        for name, data in files.items():
            dst = context / stage["name"] / name
            write_atomic(dst, data)
            record = next(r for r in stage["files"] if r.get("file") == name)
            os.utime(dst, (record["time"], record["time"]))
            runtime[name] = digest(data)
        for data in (encoded(config), encoded(manifest), blob):
            write_atomic(output / "blobs" / "sha256" / digest(data)[7:], data)
        print(
            stage["name"],
            len(manifest["layers"]),
            "layers",
            digest(encoded(manifest)),
            flush=True,
        )
    write_atomic(output / "manifest.json", encoded(manifest))
    write_atomic(
        output / "runtime.json",
        json.dumps(runtime, indent=2, sort_keys=True).encode() + b"\n",
    )
    return config, runtime


def docker_build(out, tag):
    require(
        re.fullmatch(r"[a-z0-9][a-z0-9._/-]*:[a-zA-Z0-9_.-]+", tag),
        "expected repository:tag",
    )
    # No changes to the user's existing images or tags.
    if (
        subprocess.run(
            ["docker", "image", "inspect", tag], check=False, capture_output=True
        ).returncode
        == 0
    ):
        raise FileExistsError(f"Choose an unused tag instead of {tag}")
    subprocess.run(
        [
            "docker",
            "build",
            "--no-cache",
            "--network=none",
            "--platform=linux/amd64",
            "--tag",
            tag,
            str(out / "context"),
        ],
        check=True,
    )
    verify_runtime(out, tag)


def verify_runtime(out, tag):
    inspect = json.loads(subprocess.check_output(["docker", "image", "inspect", tag]))[
        0
    ]
    main = json.loads(
        check((out / "manifest.json").read_bytes(), LOCK["stages"][-1]["manifest"])
    )
    expected = main["config"]
    cfg = json.loads(
        check(
            (out / "blobs/sha256" / expected["digest"][7:]).read_bytes(),
            expected["digest"],
            expected["size"],
        )
    )
    require(
        len(inspect["RootFS"]["Layers"]) == len(main["layers"]) == 49,
        "wrong layer count",
    )
    require(
        inspect["RootFS"]["Layers"][:47] == cfg["rootfs"]["diff_ids"][:47],
        "different base",
    )
    for key in ("Entrypoint", "Cmd", "WorkingDir", "Env", "User"):
        actual = inspect["Config"].get(key)
        expected = cfg["config"].get(key)
        require(
            actual == expected
            or (key in ("Cmd", "User") and not actual and not expected),
            key,
        )
    runtime = json.loads((out / "runtime.json").read_bytes())
    locked = {
        r["file"]: r["sha256"]
        for stage in LOCK["stages"]
        for r in stage["files"]
        if "file" in r
    }
    require(runtime == locked and len(runtime) == 7, "unexpected runtime inventory")
    names = sorted(runtime)
    cmd = [
        "docker",
        "run",
        "--rm",
        "--pull=never",
        "--network=none",
        "--read-only",
        "--workdir",
        "/opt/molmobot",
        "--entrypoint",
        "/usr/bin/sha256sum",
        inspect["Id"],
        *names,
    ]
    lines = subprocess.check_output(cmd, text=True).splitlines()
    require(
        {row.split()[1]: "sha256:" + row.split()[0] for row in lines} == runtime,
        "runtime mismatch",
    )
    print("Runtime verified:", inspect["Id"], len(names), "files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / ".work" / "build")
    parser.add_argument("--cache", type=Path, default=ROOT / ".work" / "cache")
    parser.add_argument(
        "--weights",
        type=Path,
        help="Use previously obtained skills.npz and extensions.npz",
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Disallow downloads in this Python builder",
    )
    parser.add_argument(
        "--docker", metavar="REPO:TAG", help="Also build a normal runnable Docker image"
    )
    parser.add_argument(
        "--check-image", help="Compare a local Docker image with the rebuilt runtime"
    )
    args = parser.parse_args()
    os.umask(0o077)
    if args.offline and args.docker:
        parser.error(
            "Offline mode is for reconstructing layers only. Docker may resolve the base online."
        )
    if args.check_image and (args.docker or args.weights):
        parser.error("Use --check-image with an existing --out directory")
    if args.check_image:
        verify_runtime(args.out, args.check_image)
        return
    require(sys.version_info[:2] == (3, 13), "Use CPython 3.13 for exact gzip output")
    require(
        not args.out.exists(), "Output already exists. Select a fresh --out directory."
    )
    hub = Hub(args.cache, args.offline)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as t:
        build = Path(t) / "build"
        rebuild(build, hub, args.weights)
        build.rename(args.out)
    if args.docker:
        docker_build(args.out, args.docker)


if __name__ == "__main__":
    main()
