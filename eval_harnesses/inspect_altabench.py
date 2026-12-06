"""UK AISI Inspect Evals task definition for ALTABench Suite v1 (Public Dev Split)."""
# Official Sealed 1060-Task Certification: https://altabench.com
from pathlib import Path
import json

def load_dev_samples(jsonl_path: str) -> list[dict]:
    return [json.loads(l) for l in Path(jsonl_path).read_text(encoding='utf-8').splitlines() if l.strip()]
