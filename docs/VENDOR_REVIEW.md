# Vendor review: five documentary repositories

Reviewed before anything was installed. Each repository was cloned at the commit below into a separate
directory outside this repo and read as untrusted code. **None of them is installed as a dependency.**
Two files are vendored unmodified (see `documentary/vendor/README.md`), and ideas from the others were
reimplemented in our own code.

| Repository | Commit | License | Verdict |
|---|---|---|---|
| [rexviet/documentary-kit](https://github.com/rexviet/documentary-kit) | `4ec2216` (2026-08-04) | MIT (declared in `package.json`; no LICENSE file) | **Ideas only.** Editorial-audit benchmarks reimplemented in `documentary/engine/qc.py` |
| [summitsingh/ai-video-factory](https://github.com/summitsingh/ai-video-factory) | `fc4388b` (2026-10-18) | MIT | **Vendor one file** (`source_verifier.py`, stdlib only) + ideas |
| [calesthio/OpenMontage](https://github.com/calesthio/OpenMontage) | `ba0f204` (2026-12-01) | **AGPL-3.0** | **Do not install or copy code.** Patterns only |
| [tggo/code-to-video](https://github.com/tggo/code-to-video) | `3678fa0` (2026-06-06) | MIT | **Ideas only** (narration-driven scene timing) |
| [calcuforge/explainer-video-maker](https://github.com/calcuforge/explainer-video-maker) | `3900f32` (2026-09-17) | Apache-2.0 | **Vendor one file** (`natural-narration.md`, kill list) |

## Why nothing was installed whole

* **Paid or cloud services.** OpenMontage, code-to-video and documentary-kit route narration, footage or
  images through paid APIs (ElevenLabs, OpenAI/fal/Runway-style generators, Pexels stock). The brief asks for
  free, locally executable tools and no repetitive stock footage.
* **Remotion.** documentary-kit, code-to-video, ai-video-factory and OpenMontage render with Remotion, which
  needs a paid company license for organizations above three people and adds Node + headless Chromium.
  Our renderer is Blender (bpy) + PIL + FFmpeg, already used by the Shorts pipeline.
* **GPU.** explainer-video-maker drives ComfyUI image/video models; this machine has 4 CPUs and no GPU.
* **Dependency conflicts.** ai-video-factory pins Python `<3.13` and a large stack; installing it would
  disturb the Shorts environment. The one useful module has no dependencies, so it was vendored instead.
* **AGPL-3.0 (OpenMontage).** Copying its code into this repo could oblige us to publish the whole studio
  under AGPL. No code was copied; only general ideas (stage gates, a reviewer pass) informed the design.

## Security notes

* No npm `preinstall`/`postinstall` lifecycle scripts in any `package.json`.
* No `curl | sh` installers. OpenMontage's `minicut_cli` install path only prints a message.
* `base64` decoding appears only for API audio/image payloads.
* OpenMontage ships agent instruction files (`CLAUDE.md`, `AGENTS.md`, `CURSOR.md`, ...) that would steer any
  coding agent opened in that folder. They were **not** copied into this workspace.
* explainer-video-maker contains a container-specific `ensure_remote_desktop.py`; irrelevant, not used.
* Clones live outside the repo; nothing from them is imported at runtime except the two vendored files.

## What we took from each

| Idea | From | Where it lives now |
|---|---|---|
| VO coverage bands (55–85%), dead-air clusters, VO cramming, 15–30-word narration blocks | documentary-kit editorial audit | `documentary/engine/qc.py` script gate |
| Placeholder/fake URL guard on sources | ai-video-factory `source_verifier.py` | vendored, called by the QC research gate |
| QC gate before upload, chapters + sources in the description, SRT/VTT captions | ai-video-factory | `qc.py`, `metadata.py`, `assemble.py` |
| Scene length driven by narration length | code-to-video | `narrate.py` → `timing.json` → render frame counts |
| Anti-"AI slop" narration kill list | explainer-video-maker `natural-narration.md` | vendored, used by the QC script gate |
| Explicit stages with a human approval gate | OpenMontage (pattern only) | `.claude/agents/documentary-producer.md`, `documentary/RUN_DOC.md` |

## Third-party assets used by the documentary pipeline

| Asset | License |
|---|---|
| Kokoro-82M TTS model + voices (from the kokoro-onnx GitHub release mirror) | Apache-2.0 |
| FluidR3_GM SoundFont (already used by Shorts) | MIT |
| us-atlas / world-atlas TopoJSON (`documentary/assets/geo`) | ISC; underlying Census / Natural Earth data public domain |
| Caladea, Inter, Liberation Serif (`documentary/assets/fonts`) | SIL OFL 1.1 |
| Blender (bpy), FFmpeg, NumPy, SciPy, Pillow | tools only; rendered output is ours |

Everything else (3D sets, characters, music, sound effects, maps, charts) is generated procedurally.
