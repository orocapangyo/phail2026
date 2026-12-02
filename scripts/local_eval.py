"""Run a local Positronic remote-policy evaluation under the 2026-12-02 timing rules."""
import sys

from positronic.cli import _internal_main


def run():
    # Keep the options after the policy selector so configuronic applies the override to .remote.
    args = sys.argv[1:]
    fixed = {"policy.infer_timeout", "charge_inference_time"}
    if any(arg.split("=")[0].lstrip("-").replace("-", "_") in fixed for arg in args):
        raise SystemExit("The local competition profile fixes infer_timeout=15 and charge_inference_time=True.")
    if not any(arg.startswith("--policy=") for arg in args):
        args.append("--policy=.remote")
    elif [arg for arg in args if arg.startswith("--policy=")] != ["--policy=.remote"]:
        raise SystemExit("Use --policy=.remote with the local competition profile.")
    sys.argv[1:] = ["eval", "run", *args, "--policy.infer_timeout=15", "--charge_inference_time=True"]
    _internal_main()


if __name__ == "__main__":
    run()
