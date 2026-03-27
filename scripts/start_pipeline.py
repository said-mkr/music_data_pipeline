from pathlib import Path
import subprocess
import sys


def main() -> int:
    project_dir = Path(__file__).resolve().parents[1] / "music-faker"
    command = [sys.executable, "start_realtime_pipeline.py"]

    print("Starting music-data-pipeline runtime pipeline...")
    print(f"Working directory: {project_dir}")

    result = subprocess.run(command, cwd=project_dir)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
