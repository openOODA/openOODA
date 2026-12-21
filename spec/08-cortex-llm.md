# 08 — `openOODA/cortex`: Ground-Up From-Scratch OODA-Native Multimodal LLM

> Self-contained build specification for a dedicated `cortex` agent. Zero external/gatekept base models; 100% Apache-2.0 owned weights running natively on `ooda-inference`.

## 1. Mission & Lineup

| Model | Params | Role | Primary Hardware |
|---|---|---|---|
| `cortex-nano` | 300M–500M | Custom `.oo` tokenizer + architecture from random weights. Sub-10ms local FIM/autocomplete, 24/7 OS defense watchdog, speculative drafter. | Homelab (`ringmaster`/`spotlight`/`starjammer`) |
| `cortex-core` | 1.5B–3B | Flagship ground-up autonomous OS, STEM, and `.oo` systems operator. | Colab GPUs + Homelab |
| **8-Hat & Strategist LoRAs** | `<50 MB` each | Hot-swappable adapters on one resident base model: `Builder`, `Black/Red Attacker`, `24/7 OS Defense Watchdog`, `Blue Ocean Architect`. | Single 16 GB GPU |

## 2. Five Blue Ocean Architectural Pillars

1. **Native OODA-Loop Cognition:** Explicit `<observe>`, `<orient>`, `<decide>`, `<act>` phase tokens baked into the tokenizer and training objective. Unrestricted operator bounded strictly by `CapReg64` / `ooda-authority` / `ooda-realms` / `FuelCap` / `Blackbox` — zero alignment theater.
2. **Token-Level Trust-Plane Separation (`Untrusted[T]` IFC):** Explicit `<trusted>`, `<untrusted src=...>`, and `<secret>` tokens plus a learned provenance embedding. External files, network responses, screenshots, audio, and video always enter on `<untrusted>` and are adversarially trained never to cross into `<decide>` / `<act>`.
3. **Compiler + 8-Hat Self-Play ("AlphaZero for Systems Code"):** Page-atomic (`<= 256` lines, `<= 8` fns) `.oo` generation grounded in live `~/.openooda/cards/*.oot` (`OOCARD1`) cards, graded by `ooda-compiler check --error-format=json`, `ooda-verify cycle` (`quorum_mask=255`, anti-theater), `OODA_LEAK_CHECK=1`, and refusal suites.
4. **Grammar-Guided Neuro-Symbolic Decoding (`ooda-inference`):** Live `GBNF` + `OOCARD1` + active `CapReg64` logit masking makes syntax errors, invented flags, and ungranted capability calls mathematically impossible.
5. **One Base Model + Hot-Swappable LoRAs:** Single resident model in VRAM switching hats in milliseconds, paired with continuous overnight homelab OS-delta self-play refreshes.

## 3. Four Native Cognitive Frameworks

Baked directly into `<orient>` / `<decide>` reasoning traces and GRPO reward functions (never left to fragile system prompts):

1. **Zero Trust:** Default-deny authority, token-level provenance tags, explicit minimum `CapReg64` masks and blast radius in `<decide>`, red-team failure pairs (confused deputy, TOCTOU, path traversal, unaligned reads, hidden prompt injections), and probe-before-trust rewards.
2. **First Principles:** `<orient>` explicitly separates:
   - **Hard invariants** (physics, math, byte/memory/bandwidth limits, crypto guarantees, capability lattice)
   - **Inherited assumptions** (POSIX habits and legacy defaults that are not laws of nature)
   - **Minimal mechanism** derived directly from the invariants.
3. **Systems Design:** Explicit `OWNS / DELEGATES / BOUNDARY` contracts, quantitative budgets (RAM, VRAM, `.text` ceiling, wakeups, tail latency), and survival under the seeded `with_cap` fault-injection gym (disk-full, OOM, EIO, power-cut, packet drop, Byzantine peer).
4. **Blue Ocean Opening Discovery (ERRC Canvas):** Dedicated **Strategist / Architect LoRA** trained with Eliminate–Reduce–Raise–Create reasoning and paradigm-shift case studies — eliminating legacy constraints, reducing bloat, raising determinism/security/speed, and creating capabilities unlocked only by full-stack vertical ownership.

## 4. Seven Force-Multiplier Upgrades

1. **Multi-Token Prediction (MTP, 2–4 heads):** Baked into pretraining for stronger multi-step planning and 2x–3x built-in self-speculative decoding in `ooda-inference`.
2. **Compiler-Linearized & Repair-Trace Tuples:**
   - `OOCARD1` + capability mask + Academy header (`Logline/Setup/Beats`) -> full `<= 256`-line `.oo` page
   - Broken `.oo` page + `ooda-compiler`/`ooda-verify` JSON -> minimal patch
   - Test-first synthesis (`test_functional.oo` + `test_refusal.oo` -> passing implementation)
   - Day-1 Fill-in-the-Middle (FIM)
3. **Deterministic `with_cap` OS Simulation Gym:** Millions of seeded multi-turn OS ops, debugging, and attack-defense episodes with exact deterministic outcomes.
4. **Adaptive Test-Time Compute:** `fast` (<50 ms single `<observe><act>` pass), `standard` (full OODA loop), and `deep` (parallel candidates + compiler/8-hat falsification & self-repair).
5. **Hybrid Local/Global Attention (3:1 or 4:1):** Sliding-window local + global GQA, `QK-Norm`, and `Q8_0` KV cache for 64K–128K context on a single 16 GB GPU.
6. **Zero-Retrain Episodic Memory:** Academy headers and `OOCARD1` cards indexed in `ooda-database` via BLAKE3 so weights hold reasoning while the live index holds always-fresh repo and OS state.
7. **Anti-Bluffing / Probe-First Calibration:** GRPO penalizes unverified claims and stub/theater code while rewarding read-only verification probes before committing actions.

## 5. Open English & STEM 3-Stage Curriculum

| Domain | Open Sources | License / Notes |
|---|---|---|
| English & General | `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/cosmopedia-v2`, Wikipedia, Project Gutenberg | ODC-By / Apache-2.0 / CC-BY / Public Domain |
| Mathematics | `HuggingFaceTB/finemath`, `open-web-math`, `AI-MO/NuminaMath-CoT`, Lean 4 / Mathlib | Verified with SymPy + Lean 4 during RL |
| Physics & Engineering | arXiv LaTeX (`physics`, `cond-mat`, `eess`, `cs`), OpenStax & LibreTexts (Physics, Circuits, Thermo, Mechanics), USPTO open patents | Open / CC-BY 4.0 / Public Domain |
| Chemistry | OpenStax & LibreTexts (General & Organic Chemistry), PubChem / NIST, `allenai/peS2o` | CC-BY 4.0 / Public Domain / ODC-By |
| Biology | PubMed Central Open Access (`pmc_oa`), `allenai/peS2o`, OpenStax & LibreTexts Biology & Biochemistry | CC-BY / CC0 / ODC-By |
| Code & openOODA | Permissive code (`the-stack-v2` permissive / Python-Edu) + full openOODA corpus + compiler/8-hat repair traces + `with_cap` sim | Apache-2.0 / MIT / BSD |

- **Stage 1 — Foundation Pretraining:** Broad English, STEM, permissive code, and openOODA corpus (~30B–100B tokens on Colab GPU).
- **Stage 2 — Textbook & STEM Annealing:** Learning-rate cooldown upsampling OpenStax/LibreTexts, `Cosmopedia-v2`, `FineMath`, openOODA Academy pages, and repair traces (~5B–15B tokens).
- **Stage 3 — Multi-Domain Verifiable GRPO Self-Play:** `.oo`/OS tasks (`ooda-compiler` + `ooda-verify` + `with_cap`), STEM problems (SymPy / unit solvers / Lean 4), Zero-Trust prompt-injection defense (`<untrusted>`), and ERRC Blue Ocean architecture tasks.

## 6. Unified Any-to-Any Multimodal I/O (`core/media/*` in `ooda-inference`)

Single `cortex` transformer backbone + two lightweight modality codecs (~20M–150M params each):

- **Wave M1 — Vision-IN + Audio-IN:**
  - Pictures/Vision: patch encoder / FSQ-VQ visual tokenizer for photos, diagrams, and live `ooda-compositor` frames (`PixMo`, Wikimedia Commons, OpenImages, CommonPool-CC, synthetic `ooda-2d`/`ooda-3d` renders).
  - Audio/Speech/Sound: stereo RVQ audio codec (Mimi/DAC class, 12.5–50 Hz) hearing raw voice, tone, SFX, and music directly (`Common Voice`, `LibriLight`, `People's Speech`, `MLS`, `AudioSet-CC`, `Freesound` CC0/CC-BY).
- **Wave M2 — Full-Duplex Speech, Sound & Music OUT:**
  - Same RVQ audio codec in reverse (delayed multi-stream tokens) for `<200 ms` real-time voice, SFX, and 44.1/48 kHz stereo music plus editable **MIDI / ABC notation** (`FMA CC`, `MTG-Jamendo`, `Lakh MIDI`/`MAESTRO`, `NSynth`).
- **Wave M3 — Pictures & Video OUT:**
  - Transfusion / Flow-Matching visual head for sharp pictures, expanding to keyframe + temporal delta tubelet video IN and synced latent video+audio OUT (`OpenVid-1M`, CC `Panda-70M` subset, `Open-Sora` CC datasets, Wikimedia video).
- **Security Gate:** Every sensor/output requires explicit kernel caps (`FrameCap`, `CameraCap`, `AudioInCap`, `AudioOutCap`). All external images, video, and audio enter strictly on the `<untrusted>` trust plane.

## 7. Compute Split, Verification & Release

- **Colab GPUs:** Heavy Stage 1–3 pretraining, multimodal Waves `M1`–`M3`, and large GRPO waves (preemption-safe private HF checkpoints).
- **Homelab Fleet:** `ringmaster` (2x RTX 4060 Ti 16 GB), `spotlight` (2x RTX 4060 Ti 16 GB), `starjammer` (RX 7900 + 125 GB RAM), `zebes` (RTX 3060 12 GB) for `cortex-nano`, synthetic corpus generation, `ooda-compiler`/`ooda-verify` RL verifier farm, LoRA adapters, and overnight OS-delta refreshes.
- **Visibility & Signing:** `openOODA/cortex-corpus` and `openOODA/ooda-bench` stay **PRIVATE**. Final Apache-2.0 GGUF releases are signed via `ooda-sign` (`ML-DSA-87` + `SLH-DSA-SHAKE-256`) and published to `openOODA/cortex-{nano,core,hats}`.
