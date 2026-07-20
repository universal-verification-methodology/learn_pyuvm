# learn_pyuvm

[![GitHub](https://img.shields.io/badge/GitHub-learn__pyuvm-181717?logo=github)](https://github.com/universal-verification-methodology/learn_pyuvm)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](LICENSE)
[![Role](https://img.shields.io/badge/role-Git%20submodule-orange)](https://github.com/universal-verification-methodology/learning)
[![Parent](https://img.shields.io/badge/parent-learning%20monorepo-0A9EDC)](https://github.com/universal-verification-methodology/learning)
[![Labs](https://img.shields.io/badge/labs-GitHub%20Pages-222?logo=githubpages)](https://universal-verification-methodology.github.io/learning/tools/)
[![Domain](https://img.shields.io/badge/domain-pyuvm%20%7C%20cocotb%20%7C%20Python-purple)](https://github.com/universal-verification-methodology/learn_pyuvm)

**learn_pyuvm** is the open learning path for *Python verification: cocotb → pyuvm*.

Readers and students usually **open a module README** (or the live tools) or clone this public repo. Authors edit content here (or via the parent monorepo checkout), rebuild slides/audio with **module-slides** in the parent, and push; the parent repo only stores a pinned submodule commit.


## Table of contents

- [Contents](#contents)
- [Browse or clone](#browse-or-clone)
- [Consume from the parent](#consume-from-the-parent)
- [Author: publish or update](#author-publish-or-update)
- [Two learning tracks](#two-learning-tracks)
- [Module landings](#module-landings)
- [Browser labs](#browser-labs)
- [License](#license)

## Contents

```text
learn_pyuvm/
├── README.md
├── LICENSE
├── docs/
│   ├── MODULES.md       # full module index (00–11)
│   └── TWO_TRACKS.md
├── scripts/
│   └── module.sh
├── module00-intro/
├── module10-offline-pyuvm-example/
├── …
└── module11-wrap/
```

Each module ships optional clip media (`slides.pptx` / `slides.pdf` / `video.mp4` / `quiz.json`) built with the **module-slides** skill in the parent monorepo.

## Browse or clone

- **Browser labs:** [https://universal-verification-methodology.github.io/learning/tools/](https://universal-verification-methodology.github.io/learning/tools/)
- **Legacy:** [`learn_uvm_pyuvm`](https://github.com/universal-verification-methodology/learn_uvm_pyuvm)
- **Syllabus (parent):** [`syllabus.md` § learn_pyuvm](https://github.com/universal-verification-methodology/learning/blob/main/syllabus.md#10-learn_pyuvm)

```bash
git clone https://github.com/universal-verification-methodology/learn_pyuvm.git
cd learn_pyuvm
chmod +x scripts/*.sh
./scripts/module.sh 10 --check
```

Then open [module00-intro/README.md](module00-intro/README.md).

## Consume from the parent

```bash
git clone --recurse-submodules \
  git@github.com:universal-verification-methodology/learning.git
ls courses/learn_pyuvm
```

## Author: publish or update

```bash
cd courses/learn_pyuvm
# … edit module README / CHECKLIST / EXAMPLES / transcript …
cd ../..
python .cursor/skills/module-slides/scripts/transcript_to_outline.py \
  courses/learn_pyuvm/moduleNN-slug
bash .cursor/skills/module-slides/scripts/narrate_clips.sh \
  courses/learn_pyuvm/moduleNN-slug
```

## Two learning tracks

Details: [docs/TWO_TRACKS.md](docs/TWO_TRACKS.md).

| Track | Practice surface | Start here |
|-------|------------------|------------|
| **A — Real cocotb/pyuvm** | Python + legacy [`../learn_uvm_pyuvm`](../learn_uvm_pyuvm/) | [docs/TWO_TRACKS.md](docs/TWO_TRACKS.md) |
| **B — Browser lab** | Shipped pyuvm + shared UVM sketches | [tools index](https://universal-verification-methodology.github.io/learning/tools/) |

Lab status snapshot: **all primary labs shipped** (pyuvm-specific + shared UVM sketches); module 10 is offline-only (see [docs/MODULES.md](docs/MODULES.md)).

## Module landings

Full status table: **[docs/MODULES.md](docs/MODULES.md)**. Clusters: 00 intro · 01–04 cocotb/Python · 05–09 shared UVM sketches · 10 offline · 11 wrap.

| Module | Landing |
|--------|---------|
| 00 — Welcome to pyuvm | [module00-intro](module00-intro/README.md) |
| 01 — Python async TB | [module01-python-async-tb](module01-python-async-tb/README.md) |
| 02 — cocotb triggers | [module02-cocotb-triggers](module02-cocotb-triggers/README.md) |
| 03 — cocotb DUT handle | [module03-cocotb-dut-handle](module03-cocotb-dut-handle/README.md) |
| 04 — cocotb ↔ UVM roles | [module04-cocotb-uvm-map](module04-cocotb-uvm-map/README.md) |
| 05 — UVM phases (shared sketch) | [module05-uvm-phases](module05-uvm-phases/README.md) |
| 06 — Factory (shared sketch) | [module06-uvm-factory](module06-uvm-factory/README.md) |
| 07 — Agent / seq flow | [module07-uvm-agent](module07-uvm-agent/README.md) |
| 08 — ConfigDB & objections | [module08-uvm-configdb](module08-uvm-configdb/README.md) |
| 09 — Scoreboard & multi-agent | [module09-uvm-scoreboard](module09-uvm-scoreboard/README.md) |
| 10 — Run a pyuvm example | [module10-offline-pyuvm-example](module10-offline-pyuvm-example/README.md) |
| 11 — pyuvm complete | [module11-wrap](module11-wrap/README.md) |

## Browser labs

**Shipped (pyuvm-specific):** [python-async-tb](https://universal-verification-methodology.github.io/learning/tools/python-async-tb/) · [cocotb-triggers](https://universal-verification-methodology.github.io/learning/tools/cocotb-triggers/) · [cocotb-dut-handle](https://universal-verification-methodology.github.io/learning/tools/cocotb-dut-handle/) · [cocotb-uvm-map](https://universal-verification-methodology.github.io/learning/tools/cocotb-uvm-map/). **Shipped (shared):** [uvm-phases](https://universal-verification-methodology.github.io/learning/tools/uvm-phases/) · [uvm-factory](https://universal-verification-methodology.github.io/learning/tools/uvm-factory/) · [uvm-configdb](https://universal-verification-methodology.github.io/learning/tools/uvm-configdb/) · [uvm-objections](https://universal-verification-methodology.github.io/learning/tools/uvm-objections/) · [uvm-seq-flow](https://universal-verification-methodology.github.io/learning/tools/uvm-seq-flow/) · [uvm-agent](https://universal-verification-methodology.github.io/learning/tools/uvm-agent/) · [uvm-tlm](https://universal-verification-methodology.github.io/learning/tools/uvm-tlm/) · [uvm-scoreboard](https://universal-verification-methodology.github.io/learning/tools/uvm-scoreboard/) · [uvm-multi-agent](https://universal-verification-methodology.github.io/learning/tools/uvm-multi-agent/) · [uvm-plusargs](https://universal-verification-methodology.github.io/learning/tools/uvm-plusargs/). Fidelity: Track A + [../learn_uvm_pyuvm](../learn_uvm_pyuvm/). Optional shipped literacy: [tb-anatomy](https://universal-verification-methodology.github.io/learning/tools/tb-anatomy/) · [tb-vs-uvm-map](https://universal-verification-methodology.github.io/learning/tools/tb-vs-uvm-map/).

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see [`LICENSE`](LICENSE).

Path split from [`learn_uvm_pyuvm`](https://github.com/universal-verification-methodology/learn_uvm_pyuvm). Platform tools and the parent monorepo may carry additional notices.
