"""Catch previously confirmed regressions that an HTTP 200 cannot detect."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Reviewed release boundaries. Update these with a new release, not with a trial.
ENGINE = "2026.11.26.11"
TOOLKIT = "https://github.com/DeepLinkNext/DLEngine/releases/tag/dlengine-tools-v20261227-r11-1"
BENCH = r"https://github\.com/vLLM-HUST/llm-workloads-and-benchmarks/blob/[0-9a-f]{40}/reports/"
# Limit release rules to positive claims. Archived trials, plans and negative results
# may legitimately mention these releases in the same paragraph.
RETIRED = {
    "legacy Coder host or artifact URL": r"coder\.sage\.org\.ai:(?:9443|9450)\b|/swe-bench-pro-artifacts\b",
    "publication URL redirects to HTTP": r"shuhaozhangtony\.github\.io/publications\.html|http://me\.sage\.org\.ai/",
    "placeholder analytics ID": r"\bG-X{6,}\b",
    "R12 is awaiting multi-instance acceptance": (
        r"(?<![A-Za-z0-9])R12\s*(?:已(?:经)?(?:正式)?发布|已通过验收|正式版|稳定版|"
        r"(?:is\s+|has\s+been\s+)(?:now\s+)?(?:released|stable|available|approved)\b)"
    ),
    "current inference release differs from R11": (
        r"(?:推理稳定版为|当前默认是|current default is)\s*R(?!11(?![\d.]))\d"
        r"|(?<![A-Za-z0-9])R(?!11(?![\d.]))\d+(?:\.\d+)? is stable for inference\b"
    ),
    "R11.1 is an offline toolkit": (
        r"R11\.1\s*(?:推理(?:稳定版|引擎)|引擎版本|is (?:the )?(?:stable|default) (?:inference|engine))"
        r"|--engine-version(?:\s+|=)r?11\.1\b"
    ),
}

GLOBS = ("mkdocs.yml", "docs/**/*.md", "docs/**/*.js", "overrides/**/*.html")
RETIRED.update(
    {
        "DLRL moved these files under docs": r"/DeepLinkNext/DLRL/blob/main/(?:RUNS|BW1000)\.md\b",
        "documentation repo has no latest release": r"DeepLinkNext/deeplinknext\.github\.io/releases/latest\b",
    }
)
INSTALL = "docs/getting-started/installation.md"
ENGINE_DOCS = r"https://github\.com/DeepLinkNext/DLEngine/blob/[a-f0-9]{40}/"
REQUIRED = {
    "mkdocs.yml": {},
    INSTALL: {
        "R11 pinned release notes": ENGINE_DOCS
        + "engine/versions/"
        + re.escape(ENGINE + ".md"),
        "R11 installation": r"\bdeeplink\.py install\b[^\n]*--engine-version\s+"
        + re.escape(ENGINE)
        + r"(?=\s|$)",
        "R11.1 toolkit release": re.escape(TOOLKIT),
        "R11.1 pinned guide": ENGINE_DOCS + r"tools/R11\.1\.md",
        "R11.1 checksum before self-test": (
            r"sha256sum\s+(?:-c|--check)\s+DLEngine-R11\.1-tools\.zip\.sha256\b"
            r"[\s\S]*?tools/r11_1\.py\s+self-test\b"
        ),
        "9B input URL": re.escape(
            "https://vllm-hust.sage.org.ai/data/r11-c24-screen-v1.json"
        ),
        "9B input filename": r"tools/r11_1\.py\s+c24\s+r11-c24-screen-v1\.json\b",
        "R11 Controller comparison": re.escape(
            "https://vllm-hust.sage.org.ai/controlplane/?release=r11#results"
        ),
        "R11 Controller report": BENCH + r"controller-r11-\d+/README\.md",
        "35B acceptance report": BENCH + r"r11-35b-[\w-]+/README\.md",
        "9B development report": BENCH + r"r11-isolated-[\w-]+/joint\.md",
    },
}


def check(path: str, source: str) -> list[str]:
    errors = []
    for message, pattern in RETIRED.items():
        for match in re.finditer(pattern, source, re.IGNORECASE):
            line = source.count("\n", 0, match.start()) + 1
            errors.append(f"{path}:{line}: {message}")
    for name, pattern in REQUIRED.get(path, {}).items():
        if not re.search(pattern, source, re.MULTILINE):
            errors.append(f"{path}: missing or inconsistent {name}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    root = parser.parse_args().root
    files = {
        path.relative_to(root).as_posix()
        for glob in GLOBS
        for path in root.glob(glob)
        if path.is_file()
    }
    issues = [f"{path}: required source missing" for path in REQUIRED.keys() - files]
    for path in sorted(files):
        issues.extend(check(path, (root / path).read_text(encoding="utf-8")))
    for issue in issues:
        print(issue)
    print(f"Site freshness: {len(files)} sources, {len(issues)} violations")
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
