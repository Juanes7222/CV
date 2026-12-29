import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "pdf" / "cv-juan-esteban-cardona.pdf"


def main() -> None:
    if not shutil.which("pdflatex"):
        raise SystemExit("Instala TeX Live o MiKTeX y agrega pdfLaTeX a PATH.")

    build_dir = ROOT / "build"
    build_dir.mkdir(exist_ok=True)
    OUTPUT.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=build_dir) as temp_dir:
        command = [
            "pdflatex",
            "-interaction=nonstopmode",
            "-halt-on-error",
            "-file-line-error",
            f"-output-directory={temp_dir}",
            f"-jobname={OUTPUT.stem}",
            "main.tex",
        ]
        for _ in range(2):
            subprocess.run(command, cwd=ROOT, check=True)
        (Path(temp_dir) / OUTPUT.name).replace(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
