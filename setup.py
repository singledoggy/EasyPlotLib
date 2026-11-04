import setuptools
import subprocess
from email.parser import Parser
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def get_git_version():
    # Source distributions have no .git directory. Preserve their release version.
    metadata = ROOT / "PKG-INFO"
    if not (ROOT / ".git").exists() and metadata.is_file():
        return Parser().parsestr(metadata.read_text(encoding="utf-8"))["Version"]
    try:
        description = subprocess.check_output(
            ["git", "describe", "--tags", "--long"], cwd=ROOT,
            text=True, stderr=subprocess.DEVNULL,
        ).strip()
        tag, distance, revision = description.rsplit("-", 2)
        version = tag.removeprefix("v")
        if int(distance):
            version = f"{version}.post{int(distance)}+{revision}"
        return version
    except (OSError, subprocess.CalledProcessError):
        return "0.0.0"


setuptools.setup(
    name="EasyPlotLib",
    version=get_git_version(),
    author="HanYuyang",
    author_email="17766095120@163.com",
    description="Matplotlib styles and helpers for scientific publication figures",
    long_description=(ROOT / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    url="https://github.com/singledoggy/EasyPlotLib",
    packages=setuptools.find_packages(),
    package_data={
        "EasyPlotLib": [
            "styles/*.mplstyle",
            "fonts/*.ttf",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
    install_requires=["matplotlib>=3.7", "numpy>=1.23", "Pillow>=9", "cycler>=0.10"],
    extras_require={"maps": ["cartopy>=0.21"], "stats": ["scipy>=1.9"]},
)
