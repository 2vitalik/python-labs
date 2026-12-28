"""The speech models' own process (asr/worker.py) and environment: uv keeps it in its cache, the project's venv knows
nothing of it. Started at the first question, ends with this one."""
import json
import subprocess
import tempfile
from pathlib import Path

from fetch import ENV

PACKS = {"mlx-whisper": "0.4.3", "parakeet-mlx": "0.8.2", "faster-whisper": "1.2.1", "mlx": "0.33.0"}  # faster-whisper — for its VAD
RUN = ["uv", "tool", "run", "--python", "3.12", "--from", f"mlx-whisper=={PACKS['mlx-whisper']}",
       *(x for p in list(PACKS)[1:] for x in ("--with", f"{p}=={PACKS[p]}")), "python", str(Path(__file__).parent / "asr" / "worker.py")]
MADE = {"sound": f"silero VAD, faster-whisper {PACKS['faster-whisper']}", "whisper": f"whisper-large-v3-turbo, mlx-whisper {PACKS['mlx-whisper']}",
        "parakeet": f"parakeet-tdt-0.6b-v3, parakeet-mlx {PACKS['parakeet-mlx']}"}


class Engine:
    def __init__(self):
        self.p, self.log = None, tempfile.TemporaryFile("w+")  # noqa: SIM115 — lives as long as the process it is of

    def start(self) -> subprocess.Popen:
        return subprocess.Popen(RUN, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.log, text=True, env=ENV)

    def ask(self, do: str, video: Path, **more) -> dict:
        self.p = self.p if self.p and self.p.poll() is None else self.start()
        try:
            self.p.stdin.write(json.dumps({"do": do, "path": str(video), **more}, ensure_ascii=False) + "\n")
            self.p.stdin.flush()
            answer = json.loads(self.p.stdout.readline() or "null")
        except BrokenPipeError:
            answer = None
        if answer is None:
            self.log.seek(0)
            raise SystemExit(f"рушій мовлення не працює:\n{self.log.read()[-800:]}")
        if "err" in answer:
            raise RuntimeError(answer["err"])
        return answer
