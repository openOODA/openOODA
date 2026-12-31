# ports.md — IANA-Style `400xx` OODA 4-Phase Master Port Registry (`ooda ports`)

Canonical port & local-IPC allocation across the openOODA stack (`ooda-standard/net/ports_grp/ports.oo`).
Every unprivileged network listener binds in the **`40010–40049`** OODA 4-Phase block (never ambient `0.0.0.0` without explicit opt-in). Fleet-eligible services (`4001x`–`4003x`) bind Tailscale `100.x.y.z` or `127.0.0.1`; host-local Act surfaces (`4004x`) bind **`127.0.0.1` only** by default (remote control traverses `ooda-connect` `:40021` or `ooda-bridge`).

## 1. `4001x` — Phase 1: Observe (Telemetry, Consoles & Cart Retrieval)

| Port | Proto | Service | Repo | Transport / Posture |
| :---: | :---: | :--- | :--- | :--- |
| **`40010`** | TCP | `ooda-dashboard` | `openOODA-private/ooda-dashboard` | Read-only HTTP `/console` & `/api/dashboard/bridge` |
| **`40011`** | TCP | `ooda-health` | `openOODA-private/ooda-health` | Single listener serving node health & `seat0-status` route |
| **`40012`** | TCP | `ooda-facts` | `openOODA-private/ooda-facts` | Verified `OOCART2` / `OOSIM512` facts retrieval service |
| **`40013`** | TCP | *reserved* (`ooda-monitor` / `ooda-audit`) | `openOODA-private` | Reserved Observe-phase audit collector |
| **`40014`** | TCP | `ooda-database` | `openOODA-private/ooda-database` | `127.0.0.1` default; opt-in tailnet for SQL/KV replication |

## 2. `4002x` — Phase 2: Orient (Brainstem, Mesh, Connectors & Warm LSP)

| Port | Proto | Service | Repo | Transport / Posture |
| :---: | :---: | :--- | :--- | :--- |
| **`40020`** | TCP | `ooda-bridge` *(opt-in TCP)* | `openOODA-private/ooda-bridge` | Default stays local `AF_UNIX` `~/.openooda/run/bridge.sock` |
| **`40021`** | TCP | `ooda-connect daemon` | `openOODA-private/ooda-connect` | OOH2 unprivileged peer daemon (`:443` stealth TLS is opt-in outside `ooda_port_validate`'s `400xx` block) |
| **`40022`** | TCP/UDP | `ooda-connect mesh` | `openOODA-private/ooda-connect` | OOM2 overlay mesh gossip & peer discovery |
| **`40023`** | TCP/UDP | `ooda-connect relay` | `openOODA-private/ooda-connect` | Authenticated NAT/DERP-free OOH2 relay |
| **`40024`** | UDP/TCP | `ooda-connect dns` | `openOODA-private/ooda-connect` | Split-horizon upstream for `systemd-resolved` (`127.0.0.53:53`); never fights `:53` |
| **`40025`** | TCP | `ooda-language` *(opt-in TCP)* | `openOODA-private/ooda-language` | Default stays local `AF_UNIX` `~/.openooda/run/ooda-language.sock` |

## 3. `4003x` — Phase 3: Decide (Loop Reasoning, Engine Inference & Forge Training)

| Port | Proto | Service | Repo | Transport / Posture |
| :---: | :---: | :--- | :--- | :--- |
| **`40030`** | TCP | `ooda-engine` | `openOODA-private/ooda-engine` | Primary ORE / native model inference HTTP & SSE server |
| **`40031`** | TCP | `ooda-engine` *(mesh worker)* | `openOODA-private/ooda-engine` | Distributed tensor/pipeline worker lane |
| **`40032`** | TCP | `ooda-forge` | `openOODA-private/ooda-forge` | Training / cart-adaptation telemetry coordinator (`caps` zero-net CLI default) |
| **`40033`** | TCP | *reserved* (`ooda-loop`) | `openOODA-private/ooda-loop` | Reserved standalone OODA Loop coordinator |

## 4. `4004x` — Phase 4: Act (Portals, Realms, Settings & Creative Surfaces)

| Port | Proto | Service | Repo | Transport / Posture |
| :---: | :---: | :--- | :--- | :--- |
| **`40040`** | TCP | `ooda-portal` | `openOODA-private/ooda-portal` | `127.0.0.1` only; capability-gated desktop/file/URI portal |
| **`40041`** | TCP | `ooda-realms` | `openOODA-private/ooda-realms` | `127.0.0.1` only; isolated realm/sandbox supervisor |
| **`40042`** | TCP | `ooda-settings` | `openOODA-private/ooda-settings` | `127.0.0.1` only; declarative system & policy configuration service |
| **`40043`** | TCP | `ooda-ocode` | `openOODA-private/ooda-ocode` | `127.0.0.1` only; agentic coding studio local companion endpoint |
| **`40044`** | TCP | `ooda-frame` | `openOODA-private/ooda-frame` | `127.0.0.1` only; morphic visual canvas & live media endpoint |

## 5. External Containers (Documented, Not Owned) & Local-Only IPC Law

- **External Containers**: `11434/tcp` **Ollama**, `9091/tcp` **InvokeAI** *(explicitly avoids Fedora Cockpit `:9090`)*, `8188/tcp` **ComfyUI** — bridged strictly through `ooda-bridge` under `IFC <= 2`.
- **Strictly Local-Only IPC (Never TCP)**: `ooda-bus` (**Spine**: VMO rings & `AF_UNIX` only, never network-exposed), `ooda-compiler` (`~/.openooda/run/ooda-compiler.sock`, mode `0600`, mutual kernel `SO_PEERCRED`, zero `NetCap`/`TcpCap`), `ooda-greeter` / `ooda-greeterd` (`/run/ooda-greeter/broker.sock`, `OOGREET1`, zero `NetCap`), and `ooda-compositor` / `ooda-waygate` (`$XDG_RUNTIME_DIR/ooda-compositor.sock` `OOVMO1`, `$XDG_RUNTIME_DIR/wayland-ooda`, `/run/ooda-greeter-ui/wayland-greeter`).
- **`ooda-vncgate` (Ephemeral / Opt-In TLS)**: Opt-in remote desktop gateway in `ooda-compositor` is non-resident and outside the permanent `400xx` block (bind tailnet TLS only when explicitly enabled).
- **`AF_UNIX`-Default (Opt-In TCP Only)**: `ooda-bridge` (`~/.openooda/run/bridge.sock`, opt-in `:40020`) and `ooda-language` (`~/.openooda/run/ooda-language.sock`, opt-in `:40025`).
- **Ephemeral Port Reservation**: Linux's default `net.ipv4.ip_local_port_range` (`32768 60999`) overlaps `40010–40049`, so reserve the block via `sysctl -w net.ipv4.ip_local_reserved_ports=40010-40049` (persisted in `/etc/sysctl.d/90-ooda-ports.conf`). Windows' default dynamic port range (`49152–65535`) does not overlap `40010–40049`, so no reservation is needed on Windows.
