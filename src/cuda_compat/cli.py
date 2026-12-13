import argparse
import json
import sys
from .core import assess


def main(argv=None):
    parser = argparse.ArgumentParser(prog="cuda-compat")
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check")
    check.add_argument("--driver")
    check.add_argument("--cuda")
    check.add_argument("--torch-version")
    check.add_argument("--torch-cuda")
    check.add_argument("--json", dest="json_out")
    args = parser.parse_args(argv)
    report = assess(args.driver, args.cuda, args.torch_version, args.torch_cuda)
    text = json.dumps(report, indent=2)
    if args.json_out:
        open(args.json_out, "w", encoding="utf-8").write(text + "\n")
    print(text)
    return 0 if report["ok"] else 1

if __name__ == "__main__":
    sys.exit(main())
