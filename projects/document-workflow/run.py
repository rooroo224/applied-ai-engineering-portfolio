"""Run a single fictional document through maintenance triage."""
import argparse
import json
from pathlib import Path

from workflow import MockBackend, OpenAIBackend, process

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", type=Path)
    parser.add_argument("--live", action="store_true",
                        help="Send this document to OpenAI; use fictional text only")
    args = parser.parse_args()
    backend = OpenAIBackend() if args.live else MockBackend()
    print(json.dumps(process(args.document.read_text(encoding="utf-8"), backend), indent=2))
