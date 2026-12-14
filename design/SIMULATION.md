# Simulation in StemJourney: expected-result models, and a note on PyChrono

Date: 2026-11-26 (Task D). Brand and product names are factual references only.

## 1. The decision
The project does **not** adopt a multibody dynamics engine (PyChrono or similar) as a dependency. This was decided by the human's adviser before this run; the reasons:
1. **Unmeasured inputs decide the answer.** For small printed parts, a multibody result depends on friction coefficients, contact stiffness and clearances that nobody has measured for PLA on PLA at these sizes. A precise-looking number built on guessed contact values is worse than a hand model that states its guess.
2. **Most of the year is outside rigid-body dynamics.** Water, light, sound, kitchen chemistry and biology make up most of the 98 experiments; a rigid-body engine has nothing to say about them.
3. **Install risk.** The project runs from one `.venv` (Python 3.12, uv). A large compiled engine with its own package channel is a risk to that environment and to every contributor's setup.

What the project lacked was a prediction, before a human prints, of **how large an experiment's effect is and whether a child can see it above measurement noise**. That is built: `tools/expect.py` (standard library only), per-episode `experiments/<id>/model.py` and `expected.md`, tests in `tools/test_expect.py`. Its purpose and limits are in `design/GUIDANCE.md` §5.6.

## 2. The PyChrono trial (time-boxed to 30 minutes, isolated)
Done in `scratch/pychrono_trial/` (never in `.venv`); the folder was deleted afterwards. Machine: macOS 27.2, arm64; tools available: `uv`; no conda, mamba, micromamba or pixi.

| step | command | result |
|---|---|---|
| 1. isolated venv | `uv venv scratch/pychrono_trial/venv --python 3.12` | created |
| 2. pip install | `VIRTUAL_ENV=$PWD/venv uv pip install pychrono` | installed `pychrono==1.1.0` — **the wrong package.** The PyPI name `pychrono` belongs to an unrelated timing/scheduling utility (summary: "A package for managing delays, scheduling tasks, timing functions…", homepage github.com/striatp/Pychrono). It was not imported or run, and was deleted with the folder. |
| 3. find the real package | `curl -s https://api.anaconda.org/package/projectchrono/pychrono` | Project Chrono's PyChrono ("High performance library for multiphysics and multibody dynamics simulations") is published on the **`projectchrono` conda channel**, latest 10.0.0, with builds for linux-64, linux-aarch64, osx-64, **osx-arm64** and win-64. It is not on PyPI. |
| 4. conda client | `curl -sL -o bin/micromamba https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-osx-arm64` | **not run:** downloading and running a new executable was refused by this session's permission check. No other route was tried. |
| 5. smallest rigid-body example | — | not reached |

**Outcome: PyChrono did not install, and no example ran.** Started 06:36 UTC, stopped 06:37 UTC (well inside the 30 minutes); nothing was added to the project.

The trial was part of the Task D brief; the human closed it on 2026-11-26 (Q-022): no further trial is planned. For the record only, the commands that would finish it (isolated, never in `.venv`):
```bash
cd scratch && mkdir pychrono_trial && cd pychrono_trial
curl -sL -o micromamba https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-osx-arm64 && chmod +x micromamba
MAMBA_ROOT_PREFIX=$PWD/mamba ./micromamba create -y -p $PWD/env -c projectchrono -c conda-forge python=3.12 pychrono
$PWD/env/bin/python -c "import pychrono as chrono; s=chrono.ChSystemNSC(); b=chrono.ChBodyEasyBox(0.1,0.1,0.1,1000); s.Add(b); [s.DoStepDynamics(0.01) for _ in range(100)]; print(b.GetPos())"
cd .. && rm -rf pychrono_trial
```
The last Python line is the smallest rigid-body case (a box falling under gravity for 1 s); it should print a position about 4.9 m below the start. The API names are those of PyChrono 9–10 and were not checked here.

**Lesson for later sessions:** never install `pychrono` from PyPI; it is a different project.

## 3. Where a multibody engine could later earn its place
Only where contact geometry, not an unmeasured friction value, decides the outcome, and a bench test can calibrate the one or two contact values:
1. **Cams and followers with contact** (MC-2 and later cam episodes): follower lift and lift-off at speed, jamming of a snail cam's step. A kinematic model already gives the lift profile; dynamics would add bounce and lift-off.
2. **Linkages and mechanisms with several closed loops** (four-bar walkers, a gantry, ratchets): reachable positions, dead points and binding at the ±0.15 mm tolerance, where hand geometry gets long.
3. **Rolling and bouncing objects in a printed track** (marble runs, rollers of constant width such as MA-1): whether a marble jumps a bend, timing through a run.
In each case the engine would be a design-time tool for the CAD stage, run in its own environment, with its contact values marked "assumed, not measured" until a bench test sets them; the child-facing expectation would still come from `expected.md`.
