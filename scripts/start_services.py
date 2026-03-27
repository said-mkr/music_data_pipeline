from pathlib import Path
import shutil
import subprocess
import sys


def get_compose_command() -> list[str]:
    if shutil.which("docker"):
        return ["docker", "compose"]
    if shutil.which("docker-compose"):
        return ["docker-compose"]
    raise RuntimeError("Docker Compose is not available on PATH.")


def main() -> int:
    project_dir = Path(__file__).resolve().parents[1] / "music-faker"
    compose_command = get_compose_command()
    command = [*compose_command, "up", "-d"]

    print("Starting music-data-pipeline infrastructure...")
    print(f"Working directory: {project_dir}")

    result = subprocess.run(command, cwd=project_dir)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
