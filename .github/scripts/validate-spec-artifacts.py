#!/usr/bin/env python3
"""Validate the structure and completeness of every SDD package.

Checks package naming, the file set required by each workflow (kit or
Spec-Kit) and stage, forbidden uppercase or empty artifacts, required sections
from `.github/sdd.json`, empty sections, justified NOT APPLICABLE markers,
leftover clarification markers, and a single repository constitution.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdd_lib as sdd  # noqa: E402

CHECK = "spec-artifacts"


def _stage_files(pkg: sdd.Package) -> list[str]:
    present = set(pkg.files)
    if pkg.workflow == "kit":
        order = sdd.KIT_FILES
    else:
        order = ["spec.md", "plan.md", "tasks.md"]
    last = max((order.index(n) for n in present if n in order), default=-1)
    required = order[: last + 1] if pkg.workflow != "kit" else order[: max(last + 1, 3)]
    if pkg.workflow == "spec-kit" and "plan.md" in present:
        required += ["research.md", "quickstart.md"]
    return required


def _check_sections(root, config, pkg, reporter) -> None:
    required = config["requiredSections"].get(pkg.workflow, {})
    for name, sections in required.items():
        path = pkg.files.get(name)
        if not path or not path.is_file():
            continue
        found = [sdd.normalize_title(t) for _, _, t in sdd.headings(sdd.read(path))]
        positions = []
        for section in sections:
            wanted = sdd.normalize_title(section)
            index = next((i for i, t in enumerate(found) if t.startswith(wanted)), None)
            if index is None:
                reporter.error(CHECK, sdd.rel(root, path), None, f"missing required section '{section}'")
            else:
                positions.append(index)
        if positions != sorted(positions):
            reporter.warning(CHECK, sdd.rel(root, path), None, "required sections are out of template order")


def _check_bodies(root, config, path, reporter) -> None:
    text = sdd.read(path)
    lines = text.splitlines()
    heads = sdd.headings(text)
    for position, (number, level, title) in enumerate(heads):
        end = heads[position + 1][0] - 1 if position + 1 < len(heads) else len(lines)
        body = [line for line in lines[number:end] if line.strip() and not line.strip().startswith("<!--")]
        next_level = heads[position + 1][1] if position + 1 < len(heads) else 0
        if not body and (next_level == 0 or next_level <= level) and level > 1:
            reporter.error(CHECK, sdd.rel(root, path), number,
                           f"section '{title}' is empty; add content or a NOT APPLICABLE: <reason> line")
    for number, line in enumerate(lines, start=1):
        for marker in config["notApplicableMarkers"]:
            if marker.lower() in line.lower():
                tail = line.lower().split(marker.lower(), 1)[1].strip(" *_`.")
                if not tail:
                    reporter.error(CHECK, sdd.rel(root, path), number, f"'{marker}' needs a reason")
        if "[NEEDS CLARIFICATION" in line:
            reporter.warning(CHECK, sdd.rel(root, path), number, "unresolved [NEEDS CLARIFICATION] marker")


def check_constitution(root: Path, config: dict, reporter: sdd.Reporter) -> None:
    existing = [root / p for p in config["constitutionPaths"] if (root / p).is_file()]
    if not existing:
        reporter.warning(CHECK, None, None, "no constitution found at " + ", ".join(config["constitutionPaths"]))
        return
    contents = {p.resolve(): sdd.read(p) for p in existing}
    if len(set(contents.values())) > 1:
        reporter.error(CHECK, sdd.rel(root, existing[1]), None,
                       "two different constitutions exist; keep one file or symlink the other to it")


def check(root, config, sroot, pkgs, reporter, args=None) -> None:
    check_constitution(root, config, reporter)
    for pkg in pkgs:
        where = sdd.rel(root, pkg.path)
        if not sdd.PACKAGE_NAME_RE.match(pkg.name):
            reporter.error(CHECK, where, None, "package folder must be <NNN>-<kebab-slug>")
        if pkg.workflow == "undetermined" and "spec.md" not in pkg.files:
            reporter.error(CHECK, where, None, "package has no spec.md")
            continue
        for name in _stage_files(pkg):
            if name not in pkg.files:
                reporter.error(CHECK, where, None, f"missing {name} for the {pkg.workflow} workflow at this stage")
        if pkg.workflow == "spec-kit" and "plan.md" in pkg.files:
            if "data-model.md" not in pkg.files:
                reporter.warning(CHECK, where, None, "data-model.md is absent; add it or state NOT APPLICABLE in plan.md")
            if "contracts" not in pkg.files:
                reporter.warning(CHECK, where, None, "contracts/ is absent; add contracts or contracts/README.md")
        for name, path in pkg.files.items():
            if sdd.UPPERCASE_ARTIFACT_RE.match(name) and name != "README.md":
                reporter.error(CHECK, sdd.rel(root, path), None, "uppercase artifact files are not part of either workflow")
        for path in pkg.markdown_files():
            if not sdd.read(path).strip():
                reporter.error(CHECK, sdd.rel(root, path), None, "file is empty")
                continue
            _check_bodies(root, config, path, reporter)
        _check_sections(root, config, pkg, reporter)


if __name__ == "__main__":
    sdd.run_main(check, "SDD artifact structure and completeness.")
