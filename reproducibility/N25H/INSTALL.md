# Reproducing the N25H submission

Everything below runs from this directory on Linux amd64. Read [external dependencies](THIRD_PARTY.md) before downloading any inputs. The commands perform local checks. They do not submit to the competition. Paths under `.work` are private and expendable once you have kept the results you need.

## 1. Check the package without a network or GPU

Use CPython 3.13. The reconstruction was tested with 3.13.13 and zlib 1.3.1. The paper analysis alone supports Python 3.10 and later. On a system with uv, `uv python install 3.13.13` installs the tested interpreter.

```sh
sha256sum -c SHA256SUMS --quiet
python3.13 -B -m unittest -q test_rebuild
python3.13 -B paper/analysis/verify.py
python3.13 -B paper/analysis/baseline.py
```

The first suite exercises the integrity checks, including corrupted inputs and protection against overwriting a Docker tag. The second program recalculates the reported numbers from the derived tables.

## 2. Regenerate the submission manifest and the two policy layers

```sh
python3.13 -B rebuild.py
sha256sum .work/build/manifest.json
```

A first run reads the pinned base manifest and configuration and two parameter-bearing blobs from Docker Hub with an anonymous pull token. It downloads about 18.6 MB. Only the two verified NPZ members supply model data. Each deployed Python file comes from the local source tree. The script recreates both COPY layers, their configuration records and the Docker schema 2 manifests, checking each digest against [the lock file](build.lock.json).

The expected SHA-256 for `manifest.json` is `53e5c2a57ad262caa4ceaa87f9dcf229da029b26302dfe2f68b158c6b7fcccb8`. The config digest is `2ad7a84e234b5769d74a2d10991732a5831c65a5400d99361e8a04ef603e3019`. The 47 unchanged layers are referenced by digest. This small output requires the pinned base to run.

```sh
python3.13 -B rebuild.py --offline --out .work/offline
cmp .work/build/manifest.json .work/offline/manifest.json
```

To use pre-authorised parameter files, pass `--weights /path/to/files` with both `skills.npz` and `extensions.npz` in the same directory. The base manifest and config still need to be online or present in the cache. Use `--cache PATH` to select the digest cache and `--out PATH` for a new output directory. If a blob is unavailable or fails a hash check, stop and obtain the matching authorised input. Keep the cache private. The output contains derived learned parameters.

## 3. Build a runnable Docker image

Docker Engine with a local Linux daemon is required. The first pull of base A is approximately 40.34 GB compressed. Its local image size was 52.11 GB. Allow additional disk space for Docker and the simulator. A prepared machine can reuse those base layers.

```sh
python3.13 -B rebuild.py --out .work/run --docker local/n25h:reproduced
python3.13 -B rebuild.py --out .work/run --check-image local/n25h:reproduced
docker run --rm --network=none --pull=never \
  -v "$PWD/src:/src:ro" --workdir /src --entrypoint /bin/sh \
  local/n25h:reproduced \
  -c 'PYTHONPATH=parent:policy:$PYTHONPATH /positronic/.venv/bin/python -B -m unittest -q'
```

Use a fresh tag and output path on each build. The build context is generated from the source and validated parameters in step 2. Running Docker directly against the repository root would omit those inputs. Docker resolves the pinned base and runs a clean build with networking disabled for build steps. The runtime comparison checks the 47 inherited filesystem layers, 49 total layers, startup settings and seven deployed file hashes. Expect **72** tests.

BuildKit creates fresh timestamps and history, so this runnable image generally has a different ID. The byte comparison in step 2 applies to the submitted manifest and its two generated layers. To check an already available submitted image, replace the tag after `--check-image` with its local image ID. The two acceptance checks cover different properties.

## 4. Install the optional evaluation client and try a synthetic demonstration

Use Git, uv and a CPython 3.13 environment. A separate interpreter is needed for the simulator.

```sh
uv venv --python 3.13.13 .work/client
uv pip install --python .work/client/bin/python -r requirements-client.txt
uv pip check --python .work/client/bin/python
PYTHONPATH=src:src/parent:src/policy .work/client/bin/python -B demo_fit.py
.work/client/bin/python -B run_local.py --help
```

The synthetic example fits a single controller, validates a finite 17 × 8 response and shows the change in matching between uniform +3 and +4 RGB shifts. It uses the original unit-test fixture and runs without a simulator or network after installation.

## 5. Prepare an optional RoboLab server

Use a compatible NVIDIA driver, NVIDIA Container Toolkit, Git LFS, ffmpeg, iproute2 and two GPUs. The test workstation had two RTX A5000 cards. The Docker policy used GPU 0, a 38 GiB memory limit and 14 CPU cores. Its GPU reached about 22 GiB in our first three runs. The simulator used GPU 1. These figures describe the tested configuration. They do not define minimum hardware.

Install your licensed simulator and any required assets using the [RoboLab instructions](https://github.com/NVlabs/RoboLab/tree/dc3383888b7279b4256312268a35a5f9046c44d3). Check the NVIDIA terms before installation and complete the normal simulator setup, including any required licence prompts and asset downloads. The launcher uses the installed environment and does not consent to terms for you.

```sh
git clone https://github.com/Positronic-Robotics/positronic.git .work/positronic
git -C .work/positronic checkout --detach bba4e91b340d3957661db6fe1e92693b61b49e40
git clone https://github.com/NVlabs/RoboLab.git .work/robolab
git -C .work/robolab checkout --detach dc3383888b7279b4256312268a35a5f9046c44d3
git -C .work/robolab lfs pull
(cd .work/robolab && uv sync --python 3.12 --extra isaac60)
```

The simulator stack used RoboLab 0.3.3, Isaac Sim 6.0.1 and Isaac Lab 3.0.0b2.post1. The client is pinned separately to Positronic revision `fcec6e5812cd93a2d0ed568edece887486e42ea7`. The launcher regenerates the bundled DROID metadata, verifies its hash and checks the simulator entry script.

## 6. Score a public-layout episode

```sh
.work/client/bin/python -B run_local.py \
  --image local/n25h:reproduced --build .work/run \
  --positronic .work/positronic --isaac-python .work/robolab/.venv/bin/python \
  --task FruitsMovingOrangeOrLimeTask --output .work/trials/fruit
cat .work/trials/fruit/result.json
```

The host must be able to reach a private Docker bridge. The command creates a temporary internal Docker network, starts the policy, connects the simulator on loopback and runs one native RoboLab evaluation with the default instruction and scene. It then stops its own processes and removes its temporary container and network. Select two distinct devices with `--policy-gpu` and `--sim-gpu`. The other supported tasks are `BBQSauceInBinTask` and `MouseOnKeyboardTask`. Give each trial a new output directory.

Look in `client.log` for a native score over one episode and zero unscored episodes. The client uses 15 Hz action targets, a 15 second inference timeout, charged inference time and fractional subtask credit. If setup fails, inspect `policy.log`, `simulator.log` and `client.log` for the relevant component. The launcher cannot supply missing NVIDIA software or scene assets.

Use `.work/client/bin/python -B compare_runs.py RUN_A/trial RUN_B/trial` on two local trials of one task. It pairs recorded joint and gripper commands, then checks values, times from the first observed joint state and intervals from the first command. A queued response can extend beyond episode termination. The executed parquet streams determine the counts. Treat the resulting logs and captured episodes as private.

A scored episode supports local executability. The official 210-task result remains an archived competition measurement. Consult [the evidence](evidence/README.md) for task-level differences.

