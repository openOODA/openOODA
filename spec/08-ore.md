# 08 — `openOODA-private/ooda-forge`: Ground-Up From-Scratch OODA Reasoning Engine (ORE)

> Self-contained v1.0 build specification for a dedicated `ore` agent — a human-directed **OODA Reasoning Engine (`ORE`)** for openOODA (not limited to language or any single modality; offloads intelligence and reasoning to a verified local engine on user command). **100% pure openOODA (`.oo`) from day 1**: zero external/gatekept base models and zero Python/PyTorch/external ML frameworks; pure-`.oo` `ooda-forge` builds the weights and `ooda-engine` runs them.

## 1. Mission, Lineup & Component Boundary

| Model | Params & Budget | Role | Primary Hardware |
|---|---|---|---|
| `ore-nano` | `~320M` unique params (`d=1024`, `16` heads, `4` KV, `head_dim=64`, `ffn=3072`, `12L = Prelude 2 + Core 8xK + Coda 2`, `3` global), native `1.58-bit` ternary (`~120 MB` VRAM/RAM, `<5 ms` TTFT) | Always-resident reflex: FIM/autocomplete, 24/7 OS defense watchdog, speculative drafter for `ore-core`, `<untrusted>` sanitizer. | Homelab (`ringmaster`/`spotlight`/`starjammer`/`zebes`) & iGPUs |
| `ore-core` | `~2.55B` unique params (`d=3072`, `24` heads, `4` KV, `head_dim=128`, `ffn=8192`, `24L = Prelude 2 + Core 20xK + Coda 2`, `6` global), native `1.58-bit`/Int4 (`10M` gate picks winner, `~0.6–1.4 GB` VRAM, recurrent depth `K=1..16`) | Flagship ground-up human-directed OODA Reasoning Engine (`ORE`) for OS, STEM, `.oo`, and multimodal work. | Colab GPUs + Homelab |
| **Adversarial 8-Hat & Strategist LoRAs** | `<16–50 MB` each (`<1 ms` swap) | Single-VRAM self-falsification loop on one resident base model: `Builder` -> `Red/Black Attacker` -> `Invariant Auditor` -> `Blue Ocean ERRC Architect`. | Single 16 GB GPU |

### Clean Component Boundary (`OWNS / DELEGATES / BOUNDARY`)

| Component | Owns | Boundary |
|---|---|---|
| `ooda-engine` | Minimal-TCB, TPM2-attested inference, `OOORE1` direct NVMe-to-VRAM streaming, `*.ookv` precomputed KV pages, Multi-GPU Split-KV offload, `GBNF`/`OOCARD1`/`CapReg64` constrained decoding, LoRA hot-swap, `core/media/*` multimodal I/O, and GRPO rollout serving. | Zero training or autograd code inside the production runtime. |
| `ooda-runtime` (`sat/gpu/*`) + `ooda-standard/hw/gpu/*` | Shared resident VRAM tensor pool (`res:*`, `4096` typed slots up to `16 GiB`, `128 GiB` budget), batched Tensor-Core GEMM (`NT`/`TN`/`NN`), FlashAttention fwd/bwd, Split-KV FlashDecoding, fused layer fwd/bwd kernels, 3D-RoPE, strict 2-bit IFC attention masking, BF16/FP16 mixed precision, dual STE `1.58-bit`/`Int4` kernels, GPU AdamW, timeline fences, and multi-GPU AllReduce. | **Full CUDA PTX + Vulkan SPIR-V parity** for both inference and training (`starjammer` RX 7900 XTX 24 GB trains and serves alongside NVIDIA nodes). |
| `openOODA-private/ooda-forge` (`ooda-forge`) | Pure-`.oo` standalone repo (`core/tok/*`, `core/corpus/*`, `core/train/*`, `core/rl/*`, `core/export/*`) obeying the Power-of-2 Shape Ladder (`<= 256` lines/page). | Kept standalone (not in `catalog`/`ooda-package`) until `v1.0` models ship; validated by staged silicon gating (`BF16 K=1` -> `K=1..4` -> `1.58-bit` vs `Int4` QAT -> `IFC`) and finite-difference gradient parity (`max |analytic - numeric| < 1e-4`). |

## 2. Five Blue Ocean Architectural Pillars & ERRC Canvas

1. **Native OODA-Loop Cognition + `FuelCap`-Bounded Recurrent Latent Depth (`Prelude -> Core x K -> Coda`):** Explicit `<observe>`, `<orient>`, `<decide>`, `<act>` phase tokens baked into the tokenizer and objective. One compact weight footprint scales smoothly from `K=1` (`<10 ms` reflex), `K=2–4` (standard OODA), to `K=8–16` (`60–120` effective layers of silent latent reasoning in the same VRAM footprint; global layers share a fixed KV state across loops so `K` does **not** multiply KV VRAM). Unrestricted operator bounded strictly by `CapReg64` / `ooda-authority` / `ooda-realms` / `FuelCap` / `Blackbox` — zero alignment theater.
2. **Structural IFC-Attention & Provable Secret Non-Interference:** Hardware/runtime **2-bit trust plane per KV-cache slot** (`00=KERNEL`, `01=TRUSTED`, `10=UNTRUSTED`, `11=SECRET`) enforced directly inside `ooda-runtime` attention and logit kernels. External files, network responses, screenshots, audio, and video always enter on `UNTRUSTED` (`10`): `<observe>` reads them freely, `<decide>`/`<act>` **strictly hard-mask (`-inf`) raw `UNTRUSTED` KV slots** (forcing `<observe>` to extract/sanitize facts first), and the instant any KV slot carries `plane == SECRET` (`11`), the decoder logit mask **mathematically zeros out** external-egress capability logits (`Tcp`, `Net`, `Clipboard`, `Share`).
3. **Dual Quantization-Native Training (`1.58-bit` & `Int4`) + Unified `32,768` (`2^15`) Vocab:** Support both native `1.58-bit` ternary (`{-1, 0, +1}`) and native `Int4` QAT in `ooda-runtime` / `OOORE1` (FP16/BF16 on attention, norms, and control heads) — `1.58-bit` locked for `ore-nano`, `10M` silicon gate picks the empirical winner for `ore-core`. One unified byte-safe **`32,768`** tokenizer shared across BOTH `ore-nano` and `ore-core` enables `nano -> core` speculative drafting and puts `>90%` of parameters into reasoning layers.
4. **Native `OOORE1` Format, Precomputed BLAKE3 `*.ookv` Hippocampus & Bit-Identical `Blackbox` Replay:** Primary model format is `OOORE1` — 4KB/64KB page-aligned for direct `OOVFS200` NVMe-to-VRAM streaming, per-page BLAKE3 Merkle hashes, native headers for recurrent depth / IFC planes / MTP / LoRA deltas, and embedded `ML-DSA-87` + `SLH-DSA-SHAKE-256` signatures (GGUF is an optional export converter). Installed `OOCARD1` cards and Academy headers are pre-encoded once into BLAKE3-indexed `*.ookv` KV pages in `ooda-database` for sub-millisecond DMA injection with zero retraining. Every decision emits a bit-identical `.oot` `Blackbox` log `(model_blake3, lora_blake3, K_depth, seed, CapReg64, input_hashes)`.
5. **Compiler + 8-Hat Self-Play, Grammar-Guided Decoding & Single-VRAM Adversarial Hat-Swapping:** Page-atomic (`<= 256` lines, `<= 8` fns) `.oo` generation grounded in live `~/.openooda/cards/*.oot` (`OOCARD1`), constrained by live `GBNF` + `OOCARD1` + active `CapReg64` logit masking, graded by `ooda-compiler check --error-format=json`, `ooda-verify cycle` (`quorum_mask=255`, anti-theater), `OODA_LEAK_CHECK=1`, and refusal suites, with `<1 ms` LoRA swaps running `Builder` vs. `Red/Black Attacker` vs. `Auditor` in one VRAM slot.

### Blue Ocean ERRC Canvas

| Action | Concrete Moves |
|---|---|
| **Eliminate** | Python/PyTorch/HuggingFace bloat; gatekept weights & alignment lecturing; 256K web vocabs; PTQ quality cliffs; unstructured JSON tool-calling & hallucinated flags; train/serve skew. |
| **Reduce** | VRAM by `5–10x` (quantization-native + recurrent depth); context prefill latency to ~0 (`*.ookv` + `OOORE1` NVMe-to-VRAM streaming); human RLHF labeling to ~0 (compiler + 8-hat + `with_cap` + exact STEM self-play). |
| **Raise** | Prompt-injection & exfiltration resistance (probabilistic -> structural 2-bit IFC-Attention + secret logit zeroing); code/OS correctness (grammatically valid + compiler/8-hat/leak-checked); intelligence-per-GB (recurrent `FuelCap` depth); auditability (PQC-signed reproducible lineage + `Blackbox` replay). |
| **Create** | Capability-Algebra Cognition; Structural IFC-Attention & Secret Non-Interference; Elastic `FuelCap` Depth; Zero-Retrain BLAKE3 `*.ookv` Hippocampus; Single-Binary Portable Trainer (`ooda-forge`); Single-VRAM Adversarial Hat-Swapping. |

## 3. Context Window Tiers & Multi-GPU Split-KV Offload

With hybrid `4:1` local/global GQA (`n_kv_heads=4`, `head_dim=128`, `18` local sliding-window layers capped at `W=2048` -> **`~38 MiB` constant**, plus `6` global layers at `Q8_0` `~6.4 KiB/tok`):

| Tier | Context Window | `Q8_0` KV VRAM | Placement |
|---|---|---|---|
| **Low** | `256K` | `~1.67 GiB` | Fits everywhere, including `12 GB` `zebes`. |
| **Medium (Default)** | **`512K`** | **`~3.30 GiB`** | Fits on a single `16 GB` GPU with `~10+ GB` free. |
| **High** | `1M` | `~6.57 GiB` | Fits on a single `16 GB` GPU with `~6–7 GB` free. |
| **Ultra** | **`2M`** | `~13.1 GiB` | **Both local PCIe P2P/`res:copy` and cross-node AEAD cluster Split-KV FlashDecoding** (`Q8_0` across 2+ GPUs, or single `>=20 GB` GPU like `starjammer` RX 7900 XTX 24 GB); optional `Q4_0` KV fallback (`~6.8 GiB`) on single `16 GB` GPUs. |

- **Split-KV FlashDecoding Protocol:** GPU 0 broadcasts query `Q` (`~4 KB`); each GPU computes partial FlashAttention `(O_i, lse_i)` over its KV shard in parallel and returns `~4 KB`; GPU 0 merges via exact online-softmax log-sum-exp (`~8 KB/global-layer/tok` transfer, `2x` aggregate KV bandwidth, scales beyond `2M` across 4x GPUs).
- **Long-Context Stability:** YaRN / NTK-aware 3D-RoPE scaling + logarithmic attention-temperature scaling (`s * log(L)`), trained progressively `4K` -> `32K` -> `128K` -> `512K`–`2M`.

## 4. Five Native Reasoning Frameworks

Baked directly into `<orient>` / `<decide>` reasoning traces and GRPO reward functions (never left to fragile system prompts):

1. **OODA & Energy–Maneuverability (E–M) Theory:** Boyd's Observe–Orient–Decide–Act tempo, Energy–Maneuverability (`P_s` specific excess energy / compute-vs-budget tradeoff under `FuelCap`), Destruction & Creation (analysis/synthesis), and explicit human-in-command delegation.
2. **Zero Trust:** Default-deny authority, 2-bit token-level provenance tags, explicit minimum `CapReg64` masks and blast radius in `<decide>`, red-team failure pairs (confused deputy, TOCTOU, path traversal, unaligned reads, hidden prompt injections), and probe-before-trust rewards.
3. **First Principles:** `<orient>` explicitly emits `INVARIANTS` (physics, math, byte/memory/bandwidth limits, crypto guarantees, capability lattice), `ASSUMPTIONS_DROPPED` (POSIX habits and legacy defaults), and `MINIMAL_MECHANISM` derived directly from invariants.
4. **Systems Design:** Explicit `OWNS / DELEGATES / BOUNDARY` contracts, quantitative budgets (RAM, VRAM, `.text` ceiling, wakeups, tail latency), and survival under the seeded `with_cap` fault-injection gym (`ENOSPC`, `ENOMEM`, `EIO`, power-cut, packet drop, Byzantine peer, `OODA_LEAK_CHECK=1`).
5. **Blue Ocean Strategy (ERRC Canvas):** Dedicated **Strategist / Architect LoRA** trained with Eliminate–Reduce–Raise–Create teardowns of real breakthroughs and multi-axis quantitative scoring (eliminates a real legacy bottleneck, obeys physics/budgets, passes Zero-Trust boundary audit, beats baseline on benchmark).

## 5. Seven Force-Multiplier Upgrades

1. **Multi-Token Prediction (MTP, 2–4 heads):** Baked into pretraining for stronger multi-step planning and 2x–3x built-in self-speculative decoding in `ooda-engine`.
2. **Compiler-Linearized & Repair-Trace Tuples:**
   - `OOCARD1` + capability mask + Academy header (`Logline/Setup/Beats`) -> full `<= 256`-line `.oo` page
   - Broken `.oo` page + `ooda-compiler`/`ooda-verify` JSON -> minimal patch
   - Test-first synthesis (`test_functional.oo` + `test_refusal.oo` -> passing implementation)
   - Day-1 Fill-in-the-Middle (FIM)
3. **Deterministic `with_cap` OS Simulation Gym:** Millions of seeded multi-turn OS ops, debugging, and attack-defense episodes with exact deterministic outcomes.
4. **Adaptive Test-Time Compute:** `fast` (`<50 ms`, `K=1` single `<observe><act>` pass), `standard` (`K=2–4` full OODA loop), and `deep` (`K=8–16` + parallel candidates + compiler/8-hat falsification & self-repair).
5. **Hybrid Local/Global Attention (4:1):** Sliding-window local (`W=2048`) + global GQA, `QK-Norm`, `Q8_0` KV cache, and Split-KV multi-GPU offload for `256K`–`2M` context.
6. **Zero-Retrain BLAKE3 Episodic Memory (`*.ookv`):** Academy headers and `OOCARD1` cards pre-encoded as BLAKE3-indexed KV pages in `ooda-database` so weights hold reasoning while live pages hold always-fresh OS/repo state.
7. **Anti-Bluffing / Probe-First Calibration & `Blackbox` Replay:** GRPO penalizes unverified claims and stub/theater code while rewarding read-only verification probes; every `Blackbox` mistake converts directly into a new GRPO training episode.

## 6. Three-Engine Data & Open English/STEM Curriculum

- **Engine A — Clean-Room Open Knowledge & Media (private `openOODA/ore-corpus`, ingested by pure-`.oo` `core/corpus/*`):**

| Domain | Open Sources | License / Notes |
|---|---|---|
| English & General | `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/cosmopedia-v2`, Wikipedia, Project Gutenberg | ODC-By / Apache-2.0 / CC-BY / Public Domain |
| Mathematics | `HuggingFaceTB/finemath`, `open-web-math`, `AI-MO/NuminaMath-CoT`, ProofWiki, Lean 4 / Mathlib | Verified with pure-`.oo` `ooda-standard/core/math/exact/*` (plus optional Lean 4) during RL |
| Physics & Engineering | arXiv LaTeX (`physics`, `cond-mat`, `eess`, `cs`), OpenStax & LibreTexts (Physics, Circuits, Thermo, Mechanics, Signals, Controls), USPTO open patents, RFCs | Open / CC-BY 4.0 / Public Domain |
| Chemistry | OpenStax & LibreTexts (General, Organic & Physical Chemistry), PubChem / NIST, `allenai/peS2o` | CC-BY 4.0 / Public Domain / ODC-By |
| Biology | PubMed Central Open Access (`pmc_oa`), `allenai/peS2o`, OpenStax & LibreTexts Biology & Biochemistry | CC-BY / CC0 / ODC-By |
| Code & openOODA | Permissive code (`the-stack-v2` Apache-2.0/MIT/BSD, Rust/C/LLVM/PTX/SPIR-V) + all 70 openOODA repos, git diffs, Quick Cards, `OOCARD1`, specs | Apache-2.0 / MIT / BSD |

- **Engine B — Infinite Pure-`.oo` Synthetic Generators:**
  - `.oo` compiler/verifier/repair/FIM tuple generator walking all 70 openOODA repos + git history.
  - Programmatic exact STEM generators via `ooda-standard/core/math/exact/*` + `core/science/phys/*` (algebra, calculus, ODE, mechanics, circuits, thermo, stoichiometry, DSP).
  - Synthetic multimodal ground truth rendered directly by `ooda-2d`, `ooda-3d`, `ooda-compositor`, `ooda-capella`, and `ooda-studio` (UI/3D/circuit/audio/music <-> exact `.oo` code + action traces).
- **Engine C — Cognitive Framework Baking:** Stage 2 structured `<observe>/<orient>/<decide>/<act>` traces + Stage 3 hard verifiable GRPO rewards for Zero Trust, First Principles, Systems Design, and Blue Ocean (ERRC).

- **Stage 1 — Foundation Pretraining (`K=1..2`, `4K` context):** Broad English, STEM, permissive code, openOODA corpus, and Wave 0 procedural multimodal text (~30B–100B tokens via pure-`.oo` `ooda-forge`).
- **Stage 2 — Textbook, STEM Annealing & Context Extension (`K=1..8`, `32K` -> `512K`–`2M`):** LR cooldown upsampling OpenStax/LibreTexts, `Cosmopedia-v2`, `FineMath`, openOODA Academy pages, compiler repair traces, and structured OODA traces (~5B–15B tokens).
- **Stage 3 — Multi-Domain Verifiable GRPO Self-Play (`ooda-engine` rollouts + `ooda-forge` updates):** `.oo`/OS tasks (`ooda-compiler` + `ooda-verify` + `with_cap` chaos gym), STEM problems (pure-`.oo` `ooda-standard/core/math/exact/*` + `core/science/phys/*` + optional Lean 4), Zero-Trust prompt-injection defense (`UNTRUSTED`), and ERRC Blue Ocean architecture tasks.

## 7. Multimodal-Native From Step 0 + Staged Waves (`0`–`3`)

Backbone hooks baked in at Step 0 (zero re-architecting later):
- **3D Multimodal RoPE `(t, y, x)`:** Collapses to 1D RoPE for text `(pos, 0, 0)`, 2D spatial for pictures, 3D space-time for video.
- **Hybrid Causal + Bidirectional Attention Blocks (Transfusion-ready):** Causal across text/OODA turns, bidirectional inside image/video patch blocks for both next-token prediction and flow-matching denoising.
- **Reserved Modality Tokens + 2-bit IFC Plane:** `<img_*>`, `<aud_*>`, `<vid_*>`, `<midi_*>` always enter tagged `UNTRUSTED` (`10`).

Single `ore` transformer backbone + two lightweight modality codecs (~20M–150M params each):
- **Wave 0 (Foundation):** Text, English, STEM, `.oo`, plus procedural visual/audio text (`ooda-2d`/`ooda-3d` scene code, SVG, LaTeX diagrams, ABC/MIDI music).
- **Wave M1 — Vision-IN + Audio-IN:** Visual patch / FSQ-VQ encoder (`PixMo`, Wikimedia Commons, OpenImages, CommonPool-CC, synthetic `ooda-2d`/`ooda-3d` renders) + stereo RVQ audio codec (Mimi/DAC class, 12.5–50 Hz; `Common Voice`, `LibriLight`, `People's Speech`, `MLS`, `AudioSet-CC`, `Freesound` CC0/CC-BY).
- **Wave M2 — Full-Duplex Speech, Sound & Music OUT:** Reverse RVQ delayed multi-stream tokens (`<200 ms` voice, SFX, 44.1/48 kHz stereo music) + editable **MIDI / ABC notation** (`FMA CC`, `MTG-Jamendo`, `Lakh MIDI`/`MAESTRO`, `NSynth`).
- **Wave M3 — Pictures & Video OUT:** Transfusion / Flow-Matching visual head for sharp pictures, extending to keyframe + temporal delta tubelet video IN and synced latent video+audio OUT (`OpenVid-1M`, CC `Panda-70M` subset, `Open-Sora` CC datasets, Wikimedia video).
- **Security Gate:** Every sensor/output requires explicit kernel caps (`FrameCap`, `CameraCap`, `AudioInCap`, `AudioOutCap`). All external images, video, and audio enter strictly on the `UNTRUSTED` (`10`) trust plane.

## 8. Compute Split, Staged Silicon Gating, Verification & Release

- **Staged Silicon Activation Gate (`~10M` smoke model on `ringmaster`):** Flip on one novel mechanism at a time before launching `ore-nano`: `BF16 K=1` -> `K=1..4` recurrence -> `1.58-bit/Int4` QAT -> `2-bit IFC` attention masks (each passing `max |analytic - numeric| < 1e-4` finite-difference gradient parity).
- **Colab GPUs:** Heavy Stage 1–3 pretraining, multimodal Waves `M1`–`M3`, and large GRPO waves running the self-contained pure-`.oo` `ooda-forge` binary (`libcuda.so.1`/`libvulkan.so.1` only — zero Python/pip/conda; preemption-safe private HF checkpoints).
- **Homelab Fleet:** `ringmaster` (2x RTX 4060 Ti 16 GB), `spotlight` (2x RTX 4060 Ti 16 GB), `starjammer` (RX 7900 XTX 24 GB + 125 GB RAM — full Vulkan SPIR-V train/serve parity), `zebes` (RTX 3060 12 GB) for `ore-nano`, synthetic corpus generation, `ooda-compiler`/`ooda-verify` RL verifier farm, LoRA adapters, Ultra `2M` Split-KV serving, and overnight OS-delta refreshes.
- **Reproducible Lineage, Visibility & Signing:** `openOODA/ore-corpus` and `openOODA/ooda-bench` stay **PRIVATE**. Every checkpoint records a BLAKE3 training lineage ledger (corpus shard hashes, seed, verifier ledger). Final Apache-2.0 `OOORE1` releases (plus optional GGUF export) are signed via `ooda-sign` (`ML-DSA-87` + `SLH-DSA-SHAKE-256`) and published to `openOODA/ore-{nano,core,hats}`.

## 9. Zero-Trust Continual Improvement Loop

Owning every layer of the stack (`ooda-runtime`, `Blackbox` `.oot` traces, `ooda-database`, `ooda-sign`, `ooda-engine`, and `ooda-forge`) enables continual improvement without catastrophic forgetting, secret leakage, or prompt-injection poisoning:

- **Three-Speed Learning (Zero Catastrophic Forgetting):**
  - **Fast (`0 ms`, zero weight edits):** BLAKE3-indexed `*.ookv` episodic/repo KV memory in `ooda-database`, auto-invalidated on file/card mutation.
  - **Medium (idle-GPU / nightly, `<1 ms` swap):** Frozen base `OOORE1` + verifier-gated `*.oolora` adapters (`~8–32 MB`) trained by `ore evolve` via LoRA SFT + `with_cap` GRPO over verified `.oot` failure->fix traces mixed with a `~20%` golden replay buffer, hot-swapped atomically into `ooda-engine`.
  - **Slow (periodic consolidation):** Distill/merge proven adapters into a new QAT `OOORE1` minor checkpoint (`v1.x -> v1.(x+1)`), PQC-signed via `ooda-sign` (`ML-DSA-87` + `SLH-DSA-SHAKE-256`).
- **2-Bit IFC Anti-Poisoning & Anti-Leak Scrubbing:** Any `.oot` trace span carrying `SECRET (11)` or unverified `UNTRUSTED (10)` provenance is mathematically stripped/excluded before entering `ooda-database`'s `experience_log` — secrets cannot enter weights and untrusted input cannot poison training.
- **4-Gate Jailed Promotion & Auto-Rollback Ledger:** No `*.oolora` or base roll-up activates unless it passes inside a jailed `with_cap` sandbox:
  1. `>=` baseline on the frozen golden `ooda-bench` regression suite.
  2. Strictly higher verified pass rate on the target failure cluster.
  3. `100%` pass on prompt-injection, `UNTRUSTED` isolation, and `SECRET` egress-zeroing refusal suites.
  4. Reproducible `.oot` receipt + BLAKE3/`ooda-sign` signature pinned in `ooda-database` with one-command rollback to the previous pinned adapter.

## 10. Operational Defaults (`ooda-settings`) & v1.0 Acceptance Bar

User-configurable runtime knobs live in `ooda-settings` under `ore.*`:

- **Human-in-Command Escalation (`ore.escalation`):** Default `leased-read-confirm-mutate` — read, build, verify, and local tests run automatically under active `CapReg64` leases; writes outside the workspace, git push, network egress, and secret/key operations always pause and show blast radius for explicit human approval.
- **Continual Improvement Control (`ore.evolve.schedule`, `ore.evolve.scope`):** Default `manual` (opt-in `overnight-idle` via `ooda-settings`), `per-domain` signed `*.oolora` adapters (`os`, `stem`, `media`, `strategist`) plus optional `per-project` overlay — always gated by the 4-gate jailed verifier and one-command rollback.
- **Output Style & Trace Visibility (`ore.style`, `ore.trace_view`, `ore.context_tier`):** Default `terse-engineering` (zero fluff/sycophancy), `<observe>/<orient>/<decide>` traces `collapsed` (toggleable to `live` in `ooda-settings`), and context tier `512K` (`256K` / `512K` / `1M` / `2M` selectable in `ooda-settings`).
- **Day-1 `v1.0` Acceptance Bar (`openOODA/ooda-bench`):** `100%` prompt-injection, `UNTRUSTED` isolation, and `SECRET` egress-zeroing refusal; `>= 85%` 1-shot `quorum_mask=255` + `OODA_LEAK_CHECK=1` `.oo` synthesis; `>= 80%` `ooda-standard` exact STEM verifiers; `>= 98%` needle recall across `512K–2M` Split-KV.
- **First Training Run Order:** Train and ship **`ore-nano` (`~320M`, `1.58-bit`, `~120 MB`)** end-to-end first as the full-pipeline proving ground on `starjammer`'s 3.2 TB NVMe + homelab/Colab before launching **`ore-core` (`~2.55B`)**.
