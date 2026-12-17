import argparse
import shutil
import subprocess
from pathlib import Path

PROFILES = ("software-es", "software-en", "fpga-es", "fpga-en", "master")
ROOT = Path(__file__).resolve().parents[1]


def build(profile: str) -> None:
    output_dir = ROOT / "build"
    output_dir.mkdir(exist_ok=True)
    command = [
        "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
        "-file-line-error", f"-output-directory={output_dir}",
        f"-jobname=cv-{profile}",
        rf"\def\CVProfile{{{profile}}}\input{{main.tex}}",
    ]
    for _ in range(2):
        subprocess.run(command, cwd=ROOT, check=True)
    print(f"PDF: {output_dir / f'cv-{profile}.pdf'}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the selected CV profiles.")
    parser.add_argument("profile", choices=(*PROFILES, "all"), nargs="?", default="all")
    args = parser.parse_args()
    if not shutil.which("pdflatex"):
        parser.error("pdfLaTeX was not found in PATH. Install TeX Live or MiKTeX.")
    for profile in PROFILES if args.profile == "all" else (args.profile,):
        build(profile)


if __name__ == "__main__":
    main()
