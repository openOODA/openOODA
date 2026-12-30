# ports.md — IANA-Style `400xx` OODA 4-Phase Master Port Registry (`ooda ports`)

Canonical port & local-IPC allocation across the openOODA stack (`ooda-standard/net/ports_grp/ports.oo`).
Every unprivileged network listener binds in the **`40010–40049`** OODA 4-Phase block (Tailscale `100.x.y.z` or `127.0.0.1` by default, never ambient `0.0.0.0` without explicit opt-in).

## 1. `4001x` — Phase 1: Observe (Telemetry, Consoles & Cart Retrieval)

| Port | Service | Repo | Transport / Posture |
| :---: | :--- | :--- | :--- |
| **`40010`** | `ooda-dashboard` | `openOODA-system/ooda-dashboard` | Read-only HTTP `/console` & `/api/dashboard/bridge` |
| **`40011`** | `ooda-health` / `seat0-status` | `openOODA-system/ooda-health` | Local/tailnet node health & seat telemetry |
| **`40012`** | `ooda-knowledge` | `openOODA-core/ooda-knowledge` | Verified `OOCART2` / `OOSIM512` retrieval service |
| **`40013`** | *reserved* (`ooda-monitor` / `ooda-audit`) | `@openOODA-system` | Reserved Observe-phase audit collector |

## 2. `4002x` — Phase 2: Orient (Brainstem, Mesh, Connectors & Warm LSP)

| Port | Service | Repo | Transport / Posture |
| :---: | :--- | :--- | :--- |
| **`40020`** | `ooda-bridge` *(optional TCP)* | `openOODA-core/ooda-bridge` | Default stays local `AF_UNIX` `~/.openooda/run/bridge.sock` |
| **`40021`** | `ooda-connect daemon` | `openOODA-system/ooda-connect` | OOH2 unprivileged peer daemon (`:443` stays stealth TLS option) |
| **`40022`** | `ooda-connect mesh` | `openOODA-system/ooda-connect` | OOM2 overlay mesh gossip & peer discovery |
| **`40023`** | `ooda-connect relay` | `openOODA-system/ooda-connect` | Authenticated NAT/DERP-free OOH2 relay |
| **`40024`** | `ooda-connect dns` | `openOODA-system/ooda-connect` | Split-horizon mesh name resolver |
| **`40025`** | `ooda-language` *(optional TCP)* | `openOODA-core/ooda-language` | Default stays local `AF_UNIX` `~/.openooda/run/ooda-language.sock` |

## 3. `4003x` — Phase 3: Decide (ORE Reasoning, Inference & Training)

| Port | Service | Repo | Transport / Posture |
| :---: | :--- | :--- | :--- |
| **`40030`** | `ooda-inference` | `openOODA-core/ooda-inference` | Primary ORE / native model inference HTTP & SSE server |
| **`40031`** | `ooda-inference` *(mesh worker)* | `openOODA-core/ooda-inference` | Distributed tensor/pipeline worker lane |
| **`40032`** | `ooda-torch` | `openOODA-core/ooda-torch` | Training / cart-adaptation telemetry coordinator (`caps` zero-net CLI default) |
| **`40033`** | *reserved* (`ooda-ore`) | `openOODA-core/ooda-ore` | Reserved standalone ORE coordinator |

## 4. `4004x` — Phase 4: Act (Portals, Realms, Settings & Creative Surfaces)

| Port | Service | Repo | Transport / Posture |
| :---: | :--- | :--- | :--- |
| **`40040`** | `ooda-portal` | `openOODA-system/ooda-portal` | Capability-gated desktop/file/URI portal |
| **`40041`** | `ooda-realms` | `openOODA-system/ooda-realms` | Isolated realm/sandbox supervisor |
| **`40042`** | `ooda-settings` | `openOODA-system/ooda-settings` | Declarative system & policy configuration service |
| **`40043`** | `ooda-ocode` | `openOODA-apps/ooda-ocode` | Agentic coding studio local companion endpoint |
| **`40044`** | `ooda-frame` | `openOODA-apps/ooda-frame` | Morphic visual canvas & live media endpoint |

## 5. External Containers (Documented, Not Owned) & Local-Only IPC Law

- **External Containers**: `11434` **Ollama**, `9091` **InvokeAI** *(explicitly avoids Fedora Cockpit `:9090`)*, `8188` **ComfyUI** — bridged strictly through `ooda-bridge` under `IFC <= 2`.
- **Local-Only IPC (Never TCP)**: `ooda-bus` (**Spine**: VMO rings & `AF_UNIX` only, never network-exposed), `ooda-bridge` (`~/.openooda/run/bridge.sock`), and `ooda-language` (`~/.openooda/run/ooda-language.sock`).
- **Linux Ephemeral Port Reservation**: Because Linux's default `net.ipv4.ip_local_port_range` (`32768 60999`) overlaps `40010–40049`, reserve the block via `sysctl -w net.ipv4.ip_local_reserved_ports=40010-40049` (persisted in `/etc/sysctl.d/90-ooda-ports.conf`) so outbound ephemeral sockets never collide with restarting `400xx` daemons.
