#!/usr/bin/env python3
"""Scaffold courses/learn_pyuvm from syllabus (lab-driven + dual tracks)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # courses/learn_pyuvm
COURSES = ROOT.parent
DST = ROOT

LAB_BASE_LOCAL = "http://127.0.0.1:8080/tools"
LAB_BASE_LIVE = "https://universal-verification-methodology.github.io/learning/tools"
LEGACY = "../learn_uvm_pyuvm"

# Status from disk audit (2026-07). All pyuvm/cocotb + shared UVM sketch labs Planned.
# Optional shipped literacy (not primary modules): tb-anatomy, tb-vs-uvm-map.
MODULES = [
    (0, "intro", "intro", "Welcome to pyuvm", None, None),
    (1, "python-async-tb", "lab", "Python async TB", "python-async-tb", "P"),
    (2, "cocotb-triggers", "lab", "cocotb triggers", "cocotb-triggers", "P"),
    (3, "cocotb-dut-handle", "lab", "cocotb DUT handle", "cocotb-dut-handle", "P"),
    (4, "cocotb-uvm-map", "lab", "cocotb ↔ UVM roles", "cocotb-uvm-map", "P"),
    (5, "uvm-phases", "lab", "UVM phases (shared sketch)", "uvm-phases", "P"),
    (6, "uvm-factory", "lab", "Factory (shared sketch)", "uvm-factory", "P"),
    (7, "uvm-agent", "lab", "Agent / seq flow", "uvm-agent", "P"),
    (8, "uvm-configdb", "lab", "ConfigDB & objections", "uvm-configdb", "P"),
    (9, "uvm-scoreboard", "lab", "Scoreboard & multi-agent", "uvm-scoreboard", "P"),
    (10, "offline-pyuvm-example", "offline", "Run a pyuvm example", "course-makefile", None),
    (11, "wrap", "wrap", "pyuvm complete", None, None),
]

# Secondary labs noted in syllabus combined rows (for docs / README callouts).
SECONDARY = {
    "uvm-agent": "uvm-seq-flow",
    "uvm-configdb": "uvm-objections",
    "uvm-scoreboard": "uvm-multi-agent",
}


def mod_dir(num: int, slug: str) -> Path:
    return DST / f"module{num:02d}-{slug}"


def lab_urls(lab_id: str) -> tuple[str, str]:
    return (f"{LAB_BASE_LOCAL}/{lab_id}/index.html", f"{LAB_BASE_LIVE}/{lab_id}/")


def write_module_readme(
    num: int, slug: str, kind: str, title: str, lab_id: str | None, status: str | None
) -> None:
    d = mod_dir(num, slug)
    d.mkdir(parents=True, exist_ok=True)
    nn = f"{num:02d}"
    prev = next((m for m in MODULES if m[0] == num - 1), None)
    nxt = next((m for m in MODULES if m[0] == num + 1), None)

    nav = []
    if prev:
        nav.append(f"[← {prev[3]}](../module{prev[0]:02d}-{prev[1]}/README.md)")
    else:
        nav.append("← Start")
    nav.append("[Course README](../README.md)")
    if nxt:
        nav.append(f"[{nxt[3]} →](../module{nxt[0]:02d}-{nxt[1]}/README.md)")
    else:
        nav.append("End →")
    nav_line = " · ".join(nav)

    if kind == "intro":
        body = f"""# Module {nn}: {title}

**Kind:** `intro` · Dual-track course welcome

{nav_line}

## What this course is

**learn_pyuvm** is Python verification: **cocotb → pyuvm**, mapped against SV UVM ideas from **learn_uvm2017**.

| Track | Where you practice | Best for |
|-------|--------------------|----------|
| **A — Real cocotb/pyuvm** | Local Python + cocotb + pyuvm + Verilator (or other) | Fidelity, real DUT tests |
| **B — Browser lab** | Conceptual sketches on the platform | Async / trigger / UVM-role diagrams |

Legacy course: [`{LEGACY}/`]({LEGACY}/). Sibling SV path: **learn_uvm2017**.

> **Tooling note:** pyuvm-specific browser labs are still **Planned**. Use Track A for muscle memory; optional shipped literacy: [`tb-anatomy`]({LAB_BASE_LOCAL}/tb-anatomy/index.html), [`tb-vs-uvm-map`]({LAB_BASE_LOCAL}/tb-vs-uvm-map/index.html).

## Setup (Track A)

1. Python 3 + cocotb + pyuvm (+ Verilator recommended) — see install scripts under [`{LEGACY}/`]({LEGACY}/).
2. Confirm you can run a tiny cocotb/pyuvm example from that repo.
3. Open this repo at `courses/learn_pyuvm`.

## Setup (Track B)

1. Serve the platform: `python -m http.server 8080 --directory platform` (from monorepo root).
2. Open http://127.0.0.1:8080/tools/index.html — Python / cocotb / pyuvm section (Coming soon) plus shared UVM sketches.
3. Open shipped literacy labs above while waiting on cocotb sketches.

## How to move through modules

1. Read the module **README** (outcomes).
2. Prefer Track A — most browser labs for this course are still planned.
3. Check off **CHECKLIST.md**.
4. Optional: skim `outline.yaml` / `transcript.md` for upcoming slides & clips.

## Media (planned)

| Artifact | Path |
|----------|------|
| Outline | [outline.yaml](outline.yaml) |
| Transcript stub | [transcript.md](transcript.md) |
| Slides / video | generate later with **module-slides** |

## Next

→ [Module 01: Python async TB](../module01-python-async-tb/README.md)
"""
    elif kind == "wrap":
        body = f"""# Module {nn}: {title}

**Kind:** `wrap`

{nav_line}

## You can now

- Sketch a Python async TB and map cocotb triggers / DUT handles
- Map cocotb/pyuvm roles onto SV UVM (phases, factory, agent, config, scoreboard)
- Run at least one offline pyuvm example from the legacy course
- Compare this path to **learn_uvm2017** and know when each fits

## Dual-track recap

If you mainly used **Track A**, revisit browser sketches as they ship.  
If you mainly waited on **Track B**, finish module 10 offline before claiming the track complete.

## Next courses

→ **learn_uvm2017** · **learn_verification_planning_management** · protocol courses  
Syllabus ladder: [../../syllabus.md](../../syllabus.md#suggested-learning-ladder)

## Checklist

- [ ] I completed Track A for the modules I care about (browser optional)
- [ ] I ran at least one real pyuvm/cocotb example
- [ ] I can say how this differs from SV UVM in **learn_uvm2017**
"""
    elif kind == "offline":
        body = f"""# Module {nn}: {title}

**Kind:** `offline` · Activity: course repo / Makefile

{nav_line}

## Outcomes

After this module you can **build and run** a pyuvm (or cocotb) example offline (not in the browser).

## Practice surface (Track A only)

1. Open the legacy course: [`{LEGACY}/`]({LEGACY}/).
2. Follow that repo’s README / module scripts for a small pyuvm + Verilator (or other) example.
3. Capture the command line you used and the pass/fail result in your notes.

```bash
# Typical shape (exact targets vary by legacy module):
cd courses/learn_uvm_pyuvm
# … see scripts/ and module READMEs …
```

## Track B

Optional: [`tb-vs-uvm-map`]({LAB_BASE_LIVE}/tb-vs-uvm-map/) · [`tb-anatomy`]({LAB_BASE_LIVE}/tb-anatomy/).

## Media (planned)

| Artifact | Path |
|----------|------|
| Outline | [outline.yaml](outline.yaml) |
| Transcript stub | [transcript.md](transcript.md) |
| Slides / video | screen-capture of real toolchain (module-slides) |
"""
    else:
        assert lab_id and status
        local, live = lab_urls(lab_id)
        status_note = (
            "Shipped"
            if status == "S"
            else "Planned (Coming soon on tools index — use Track A until it ships)"
        )
        sec = SECONDARY.get(lab_id)
        extra = ""
        if sec:
            extra = f"\n\n> Syllabus also pairs this with planned **`{sec}`** (split into its own module when recording clips).\n"
        body = f"""# Module {nn}: {title}

**Kind:** `lab` · Primary lab: `{lab_id}` · **{status_note}**

{nav_line}
{extra}
## Outcomes

After this module you can explain and practice the ideas taught by **`{lab_id}`**, in the browser and/or with a real cocotb/pyuvm sketch.

## Two tracks (pick one or both)

### Track A — Real cocotb/pyuvm (hands-on)

1. Open [EXAMPLES.md](EXAMPLES.md) and work the prompts.
2. Complete [CHECKLIST.md](CHECKLIST.md); use [`{LEGACY}/`]({LEGACY}/) when helpful.
3. Optional self-check: `./scripts/module.sh {nn} --check` (from course root).

### Track B — Browser lab (online)

1. Local: [{local}]({local})
2. Live: [{live}]({live})
3. Load the **starter example**, then work challenges (or note Coming soon).
4. Check off the Track B items in [CHECKLIST.md](CHECKLIST.md).

> Concept labs are literacy tools — they do not replace installing cocotb/pyuvm and driving a DUT.

## Media (planned)

| Artifact | Path |
|----------|------|
| Outline | [outline.yaml](outline.yaml) |
| Transcript stub | [transcript.md](transcript.md) |
| Slides / video | generate later with **module-slides** |

## Files

```
module{nn}-{slug}/
├── README.md
├── CHECKLIST.md
├── EXAMPLES.md
├── outline.yaml
├── transcript.md
└── (optional) examples/
```
"""
    (d / "README.md").write_text(body, encoding="utf-8")


def write_checklist(num: int, slug: str, kind: str, title: str, lab_id: str | None) -> None:
    d = mod_dir(num, slug)
    nn = f"{num:02d}"
    if kind == "intro":
        text = f"""# Module {nn} checklist — {title}

## Setup

- [ ] Python + cocotb/pyuvm install attempted (or noted why deferred)
- [ ] Opened this repo at `courses/learn_pyuvm`
- [ ] Peeked at [`{LEGACY}/`]({LEGACY}/)
- [ ] Opened optional literacy: `tb-anatomy` and/or `tb-vs-uvm-map`

## Mindset

- [ ] I understand this is cocotb → pyuvm, not a full SV UVM course
- [ ] I know Track A (real Python TB) is the fidelity path today
"""
    elif kind == "wrap":
        text = f"""# Module {nn} checklist — {title}

- [ ] Reviewed outcomes in [README.md](README.md)
- [ ] Compared this path to learn_uvm2017 in my notes
"""
    elif kind == "offline":
        text = f"""# Module {nn} checklist — {title}

- [ ] Built/ran at least one example under [`{LEGACY}/`]({LEGACY}/)
- [ ] Noted the command line and result
- [ ] Know this is not a browser lab
"""
    else:
        text = f"""# Module {nn} checklist — {title}

## Track A — Real cocotb/pyuvm

- [ ] Worked through at least one prompt in [EXAMPLES.md](EXAMPLES.md)
- [ ] Can explain the outcome in my own words

## Track B — Browser lab (`{lab_id}`)

- [ ] Opened the lab (local or live) **or** noted Coming soon
- [ ] If shipped: loaded starter + completed a few challenges

## Done when

- [ ] I can do the task offline **or** I finished the browser challenges (preferably both when shipped)
"""
    (d / "CHECKLIST.md").write_text(text, encoding="utf-8")


def write_examples_md(num: int, slug: str, kind: str, title: str) -> None:
    d = mod_dir(num, slug)
    nn = f"{num:02d}"
    if kind == "lab":
        text = f"""# Module {nn} examples — {title}

Track A (cocotb / pyuvm literacy). Browser lab may still be planned.

## Prompts

1. Restate the core idea of **{title}** in one sentence.
2. Sketch one tiny Python fragment or role diagram (async test, RisingEdge, DUT handle, …).
3. Optional: peek at [`{LEGACY}/`]({LEGACY}/) for a matching example.

## Stretch

When the browser lab ships, redo the same idea with the starter challenges.
"""
    elif kind == "offline":
        text = f"""# Module {nn} examples — {title}

Offline only. Follow [`{LEGACY}/`]({LEGACY}/) module READMEs / Makefiles.

## Prompt

1. Pick one small DUT + cocotb/pyuvm flow from the legacy course.
2. Record: commands, pass/fail, and one thing you would change next time.
"""
    else:
        text = f"""# Module {nn} — no example trees

This is an `{kind}` module. See [README.md](README.md).
"""
    (d / "EXAMPLES.md").write_text(text, encoding="utf-8")


def write_outline_transcript(num: int, slug: str, kind: str, title: str, lab_id: str | None) -> None:
    d = mod_dir(num, slug)
    nn = f"{num:02d}"
    (d / "outline.yaml").write_text(
        f"""# Module {nn} outline
title: "{title}"
kind: {kind}
lab: {lab_id or "null"}
slides:
  - Course context / Python vs SV UVM
  - Core idea (1 concept)
  - Track B: show lab starter if shipped (else diagram)
  - Track A: real Python / cocotb cue
  - Common pitfalls
  - Your turn + quiz prompt
duration_minutes: 8
""",
        encoding="utf-8",
    )
    if kind == "offline":
        show_b = "Optional: tb-vs-uvm-map / tb-anatomy refresher."
        show_a = "Screen-capture a real cocotb/pyuvm run from the legacy course."
    elif lab_id:
        show_b = f"Open the browser lab, `{lab_id}` (or note Coming soon and show a diagram)."
        show_a = "Show a tiny Python / pyuvm fragment from EXAMPLES.md or the legacy repo."
    else:
        show_b = "Point at Python / UVM sketch sections on the tools index."
        show_a = "Show the Python vs SV UVM map."
    (d / "transcript.md").write_text(
        f"""# Module {nn} transcript — {title}

> Stub for voiceover / clip. Expand when recording (module-slides).

## Hook

Python can drive chips too — cocotb and pyuvm make that practical. This module: **{title}**.

## Teach

(3–5 sentences on the concept.)

## Show Track B

{show_b}

## Show Track A

{show_a}

## Your turn

Complete the checklist for at least one track. Then take the short quiz.
""",
        encoding="utf-8",
    )


def write_docs_index() -> None:
    docs = DST / "docs"
    docs.mkdir(exist_ok=True)
    rows = []
    for num, slug, kind, title, lab_id, status in MODULES:
        lab = f"`{lab_id}`" if lab_id else "—"
        if lab_id in SECONDARY:
            lab = f"`{lab_id}` / `{SECONDARY[lab_id]}`"
        st = status or "—"
        rows.append(
            f"| {num:02d} | `{kind}` | [{title}](../module{num:02d}-{slug}/README.md) | {lab} | {st} |"
        )
    (docs / "MODULES.md").write_text(
        f"""# learn_pyuvm — module index

Lab-driven syllabus (pass 3). Full product syllabus: [../../syllabus.md](../../syllabus.md#10-learn_pyuvm).

| # | Kind | Module | Lab | Status |
|---|------|--------|-----|--------|
{chr(10).join(rows)}

## Dual tracks

See [TWO_TRACKS.md](TWO_TRACKS.md). Legacy: [`{LEGACY}/`]({LEGACY}/).

## Tooling snapshot

**pyuvm/cocotb browser labs:** all **Planned**.  
**Optional shipped literacy:** `tb-anatomy`, `tb-vs-uvm-map` (and related SV TB sketches under tools).  
**Fidelity:** Track A + legacy [`{LEGACY}/`]({LEGACY}/).
""",
        encoding="utf-8",
    )
    (docs / "TWO_TRACKS.md").write_text(
        f"""# Two learning tracks

## Track A — Real cocotb / pyuvm

Practice with local Python + cocotb + pyuvm (+ Verilator or other).

- Prompts under each `moduleNN-*/EXAMPLES.md`
- Full examples in [`{LEGACY}/`]({LEGACY}/)
- Self-check: `./scripts/module.sh NN --check`
- Module 10 is **offline-only**

## Track B — Browser lab

- Local tools: {LAB_BASE_LOCAL}/
- Live: {LAB_BASE_LIVE}/
- **pyuvm-specific labs are Planned** (`python-async-tb`, cocotb triggers/handle/map, shared UVM sketches)
- **Optional shipped literacy:** `tb-anatomy`, `tb-vs-uvm-map`

## Recommended path

1. Intro + install cocotb/pyuvm
2. Track A through async → triggers → DUT handle using legacy examples
3. Shared UVM-role modules via diagrams + legacy + optional `tb-vs-uvm-map`
4. Module 10 offline run
5. Return to browser labs as they ship
""",
        encoding="utf-8",
    )


def write_course_readme() -> None:
    landing = [
        f"| {num:02d} — {title} | [module{num:02d}-{slug}](module{num:02d}-{slug}/README.md) |"
        for num, slug, _k, title, *_ in MODULES
    ]
    shipped = sum(1 for m in MODULES if m[5] == "S")
    planned = sum(1 for m in MODULES if m[5] == "P")
    (DST / "README.md").write_text(
        "\n".join(
            [
                "# learn_pyuvm",
                "",
                "[![GitHub](https://img.shields.io/badge/GitHub-learn__pyuvm-181717?logo=github)](https://github.com/universal-verification-methodology/learn_pyuvm)",
                "[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](LICENSE)",
                "[![Role](https://img.shields.io/badge/role-Git%20submodule-orange)](https://github.com/universal-verification-methodology/learning)",
                "[![Parent](https://img.shields.io/badge/parent-learning%20monorepo-0A9EDC)](https://github.com/universal-verification-methodology/learning)",
                "[![Labs](https://img.shields.io/badge/labs-GitHub%20Pages-222?logo=githubpages)](https://universal-verification-methodology.github.io/learning/tools/)",
                "[![Domain](https://img.shields.io/badge/domain-pyuvm%20%7C%20cocotb%20%7C%20Python-purple)](https://github.com/universal-verification-methodology/learn_pyuvm)",
                "",
                "**learn_pyuvm** is the open learning path for *Python verification: cocotb → pyuvm*.",
                "",
                "Readers and students usually **open a module README** (or the live tools) or clone this public repo. Authors edit content here (or via the parent monorepo checkout), rebuild slides/audio with **module-slides** in the parent, and push; the parent repo only stores a pinned submodule commit.",
                "",
                "",
                "## Table of contents",
                "",
                "- [Contents](#contents)",
                "- [Browse or clone](#browse-or-clone)",
                "- [Consume from the parent](#consume-from-the-parent)",
                "- [Author: publish or update](#author-publish-or-update)",
                "- [Two learning tracks](#two-learning-tracks)",
                "- [Module landings](#module-landings)",
                "- [Browser labs](#browser-labs)",
                "- [License](#license)",
                "",
                "## Contents",
                "",
                "```text",
                "learn_pyuvm/",
                "├── README.md",
                "├── LICENSE",
                "├── docs/",
                "│   ├── MODULES.md       # full module index (00–11)",
                "│   └── TWO_TRACKS.md",
                "├── scripts/",
                "│   └── module.sh",
                "├── module00-intro/",
                "├── module10-offline-pyuvm-example/",
                "├── …",
                "└── module11-wrap/",
                "```",
                "",
                "Videos and decks are optional per module. Generate with the **module-slides** skill in the parent monorepo when ready.",
                "",
                "## Browse or clone",
                "",
                "- **Browser labs:** [https://universal-verification-methodology.github.io/learning/tools/](https://universal-verification-methodology.github.io/learning/tools/)",
                "- **Legacy:** [`learn_uvm_pyuvm`](https://github.com/universal-verification-methodology/learn_uvm_pyuvm)",
                "- **Syllabus (parent):** [`syllabus.md` § learn_pyuvm](https://github.com/universal-verification-methodology/learning/blob/main/syllabus.md#10-learn_pyuvm)",
                "",
                "```bash",
                "git clone https://github.com/universal-verification-methodology/learn_pyuvm.git",
                "cd learn_pyuvm",
                "chmod +x scripts/*.sh",
                "./scripts/module.sh 10 --check",
                "```",
                "",
                "Then open [module00-intro/README.md](module00-intro/README.md).",
                "",
                "## Consume from the parent",
                "",
                "```bash",
                "git clone --recurse-submodules \\",
                "  git@github.com:universal-verification-methodology/learning.git",
                "ls courses/learn_pyuvm",
                "```",
                "",
                "## Author: publish or update",
                "",
                "```bash",
                "cd courses/learn_pyuvm",
                "# … edit module README / CHECKLIST / EXAMPLES / transcript …",
                "cd ../..",
                "python .cursor/skills/module-slides/scripts/transcript_to_outline.py \\",
                "  courses/learn_pyuvm/moduleNN-slug",
                "bash .cursor/skills/module-slides/scripts/narrate_clips.sh \\",
                "  courses/learn_pyuvm/moduleNN-slug",
                "```",
                "",
                "## Two learning tracks",
                "",
                "Details: [docs/TWO_TRACKS.md](docs/TWO_TRACKS.md).",
                "",
                "| Track | Practice surface | Start here |",
                "|-------|------------------|------------|",
                f"| **A — Real cocotb/pyuvm** | Python + legacy [`{LEGACY}`]({LEGACY}/) | [docs/TWO_TRACKS.md](docs/TWO_TRACKS.md) |",
                f"| **B — Browser lab** | Mostly planned; optional literacy | [tb-vs-uvm-map]({LAB_BASE_LIVE}/tb-vs-uvm-map/) · [tb-anatomy]({LAB_BASE_LIVE}/tb-anatomy/) |",
                "",
                f"Lab status snapshot: **{shipped} shipped** primary browser labs · **{planned} planned**; module 10 is offline (see [docs/MODULES.md](docs/MODULES.md)).",
                "",
                "## Module landings",
                "",
                "Full status table: **[docs/MODULES.md](docs/MODULES.md)**. Clusters: 00 intro · 01–04 cocotb/Python · 05–09 shared UVM sketches · 10 offline · 11 wrap.",
                "",
                "| Module | Landing |",
                "|--------|---------|",
                *landing,
                "",
                "## Browser labs",
                "",
                f"**Not enough pyuvm-specific tools yet.** All primary labs are **Planned:** `python-async-tb`, `cocotb-triggers`, `cocotb-dut-handle`, `cocotb-uvm-map`, plus shared UVM sketches (`uvm-phases` … `uvm-scoreboard`). Fidelity: Track A + [{LEGACY}]({LEGACY}/). Optional shipped literacy: [tb-anatomy](https://universal-verification-methodology.github.io/learning/tools/tb-anatomy/) · [tb-vs-uvm-map](https://universal-verification-methodology.github.io/learning/tools/tb-vs-uvm-map/).",
                "",
                "## License",
                "",
                "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see [`LICENSE`](LICENSE).",
                "",
                "Path split from [`learn_uvm_pyuvm`](https://github.com/universal-verification-methodology/learn_uvm_pyuvm). Platform tools and the parent monorepo may carry additional notices.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def write_scripts() -> None:
    scripts = DST / "scripts"
    scripts.mkdir(exist_ok=True)
    (scripts / "module.sh").write_text(
        r"""#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
NN="${1:-}"
shift || true
if [[ -z "$NN" || "$NN" == "--help" ]]; then
  echo "Usage: $0 NN [--check|--demo|--help]"
  exit 0
fi
NN="$(printf '%02d' "$((10#$NN))")"
MOD_DIR="$(find "$ROOT" -maxdepth 1 -type d -name "module${NN}-*" | head -1)"
if [[ -z "$MOD_DIR" ]]; then
  echo "No module directory for $NN"
  exit 1
fi
ACTION="${1:---check}"
case "$ACTION" in
  --check)
    echo "Module $NN self-check (Track A environment)"
    echo "Module dir: $MOD_DIR"
    command -v bash >/dev/null && echo "[OK] bash"
    if command -v python3 >/dev/null 2>&1; then
      echo "[OK] python3: $(python3 --version 2>&1)"
    elif command -v python >/dev/null 2>&1; then
      echo "[OK] python: $(python --version 2>&1)"
    else
      echo "[INFO] python not on PATH"
    fi
    python_bin="$(command -v python3 || command -v python || true)"
    if [[ -n "$python_bin" ]]; then
      "$python_bin" -c "import cocotb" 2>/dev/null && echo "[OK] cocotb import" || echo "[INFO] cocotb not importable"
      "$python_bin" -c "import pyuvm" 2>/dev/null && echo "[OK] pyuvm import" || echo "[INFO] pyuvm not importable"
    fi
    LEGACY="$(cd "$ROOT/.." && pwd)/learn_uvm_pyuvm"
    if [[ -d "$LEGACY" ]]; then
      echo "[OK] legacy course present: $LEGACY"
    else
      echo "[INFO] legacy learn_uvm_pyuvm not checked out"
    fi
    [[ -f "$MOD_DIR/EXAMPLES.md" ]] && echo "[OK] EXAMPLES.md"
    [[ -f "$MOD_DIR/CHECKLIST.md" ]] && echo "[OK] CHECKLIST.md"
    ;;
  --demo)
    echo "Demo: open $MOD_DIR/EXAMPLES.md and README.md"
    ;;
  *)
    echo "Unknown option: $ACTION"
    exit 1
    ;;
esac
""",
        encoding="utf-8",
    )
    (scripts / "README.md").write_text(
        """# Scripts

| Script | Purpose |
|--------|---------|
| `module.sh NN` | `--check` / `--demo` for module number `NN` |
| `_scaffold_course.py` | Regenerate course stubs from syllabus (authors) |

```bash
chmod +x scripts/*.sh
./scripts/module.sh 10 --check
```
""",
        encoding="utf-8",
    )


def write_license() -> None:
    src = COURSES / "learn_unix" / "LICENSE"
    dst = DST / "LICENSE"
    if src.exists():
        dst.write_text(
            src.read_text(encoding="utf-8").replace("learn_unix", "learn_pyuvm"),
            encoding="utf-8",
        )
    else:
        dst.write_text(
            "Creative Commons Attribution 4.0 International (CC BY 4.0)\n\n"
            "Copyright (c) The learn_pyuvm contributors.\n\n"
            "https://creativecommons.org/licenses/by/4.0/\n",
            encoding="utf-8",
        )


def main() -> None:
    DST.mkdir(parents=True, exist_ok=True)
    write_license()
    write_course_readme()
    write_docs_index()
    write_scripts()
    for num, slug, kind, title, lab_id, status in MODULES:
        print(f"module{num:02d}-{slug} …")
        write_module_readme(num, slug, kind, title, lab_id, status)
        write_checklist(num, slug, kind, title, lab_id)
        write_examples_md(num, slug, kind, title)
        write_outline_transcript(num, slug, kind, title, lab_id)
    print("Done:", DST)


if __name__ == "__main__":
    main()
