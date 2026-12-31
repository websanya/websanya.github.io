# I build tools for muOS handhelds, macOS & servers, and AI agents & bots. All open source on GitHub.

> These are the projects I build for my handhelds, home servers and day-to-day engineering work. Each project links to its source code and setup instructions.

- [Canonical page](https://websanya.github.io/)
- [Root llms.txt](https://websanya.github.io/llms.txt)
- Author Alexander Goncharov (`websanya`), site [websanya.ru](https://websanya.ru/)
- [Support me on Boosty](https://boosty.to/websanya). Your support helps me test on real hardware and pay for the APIs my bots use.

## muOS handhelds

### NeoRetro for muOS

Dark and Light theme pair for muOS (MustardOS) 2601 Jacaranda, 2606 Andromeda, and 2612 Supernova. Separate native layouts for five resolutions (640x480 to 1280x720), a horizontal Explore carousel, Theme Lab splash palettes on 2612, and firmware-specific Companion archives that install without SSH. Opaque in-game HUD overlays ship for 2601 and 2606 (2612 dropped them).

- [Landing & docs](https://websanya.github.io/muos-neoretro/)
- [GitHub repo](https://github.com/websanya/muos-neoretro)
- [llms.txt](https://websanya.github.io/muos-neoretro/llms.txt)

### muos-observer

Self-hosted playtime and battery tracker for muOS 2606 Andromeda and 2612 Supernova handhelds, written in Go with SQLite. Adds Battery Lab wake.trace kernel S3 sleep analysis, 1080x1350 summary cards, RetroAchievements sync, Home Assistant MQTT auto-discovery, and Prometheus, Grafana, Zabbix, and Loki exports with no telemetry writes to microSD.

- [Landing & docs](https://websanya.github.io/muos-observer/)
- [GitHub repo](https://github.com/websanya/muos-observer)
- [llms.txt](https://websanya.github.io/muos-observer/llms.txt)

### muos-theme-lint

Checks muOS 2606 and 2612 Supernova theme configs for INI/JSON scheme load order, Theme Lab splash files, and PlutoSVG glyph compatibility. Runs as a zero-dependency Python CLI and GitHub Action.

- [GitHub repo](https://github.com/websanya/muos-theme-lint)

### muos-device-lab

Remote E2E QA harness for muOS handhelds over SSH on Python 3.12+ with no third-party packages. Injects input via evemu-event and grabs screenshots via screen.sh (verified on Anbernic RG40XX H across muOS 2606 and 2612; audiocodec volume and read-only USB controller snapshots verified on 2612).

- [GitHub repo](https://github.com/websanya/muos-device-lab)

## macOS and system tools

### throne-sentinel

Fail-closed firewall guard for Throne headless on macOS (PF), Windows (WFP), and Linux (nftables). Cuts external traffic if the tunnel drops. Includes a tray controller, localhost Battle-Card UI, CLI, and SHA-256 verified updater in Rust without Electron.

- [Landing & docs](https://websanya.github.io/throne-sentinel/)
- [GitHub repo](https://github.com/websanya/throne-sentinel)
- [llms.txt](https://websanya.github.io/throne-sentinel/llms.txt)

### homebrew-tap

My Homebrew tap for macOS CLI and menu-bar tools. Currently distributes throne-sentinel (brew install websanya/tap/throne-sentinel).

- [GitHub repo](https://github.com/websanya/homebrew-tap)

### scoop-bucket

My Scoop bucket for Windows CLI and tray tools. Currently distributes throne-sentinel (scoop install websanya/throne-sentinel).

- [GitHub repo](https://github.com/websanya/scoop-bucket)

### backup-proof

Python 3.12+ CLI with no external dependencies. Checks Restic snapshot age, verifies required files inside the latest backup, and catches local config drift. Writes JSON, Prometheus textfile metrics, and no-redirect Healthchecks pings.

- [Landing & docs](https://websanya.github.io/backup-proof/)
- [GitHub repo](https://github.com/websanya/backup-proof)
- [llms.txt](https://websanya.github.io/backup-proof/llms.txt)

### fleet-vpn-telemetry

Collects per-client VPN telemetry across WireGuard, AmneziaWG, Xray/VLESS, and TrustTunnel on Python 3.12+ with zero dependencies. Splits direct and relay traffic paths and writes JSON, Zabbix LLD, and Prometheus textfile metrics.

- [Landing & docs](https://websanya.github.io/fleet-vpn-telemetry/)
- [GitHub repo](https://github.com/websanya/fleet-vpn-telemetry)
- [llms.txt](https://websanya.github.io/fleet-vpn-telemetry/llms.txt)

### grafana-dashboard-linter

Static linter for Grafana dashboard JSON on Python 3.12+ with no dependencies (CLI, GitHub Action, and pre-commit hook). Flags broken /d/<uid> links, gridPos overlaps, bad datasources, Light/Dark contrast issues, and optional 390px mobile rules in SARIF 2.1.0.

- [Landing & docs](https://websanya.github.io/grafana-dashboard-linter/)
- [GitHub repo](https://github.com/websanya/grafana-dashboard-linter)
- [llms.txt](https://websanya.github.io/grafana-dashboard-linter/llms.txt)

### zen-toolkit

Modular WordPress plugin with 20 toggleable tweaks across security, speed, markup, and content. Adds X-Zen-CSP script hashing for nginx, Markdown and llms.txt endpoints, DNT/GPC analytics, WebP delivery, and SHA-256 verified GitHub Releases updates.

- [Landing & docs](https://websanya.github.io/zen-toolkit/)
- [GitHub repo](https://github.com/websanya/zen-toolkit)
- [llms.txt](https://websanya.github.io/zen-toolkit/llms.txt)

### PR Horizon

Self-hosted GitHub PR and issues dashboard in Rust, Nuxt 4, and SQLite. Combines PR and issues in a unified Inbox with Maintainer, My PRs, and My Issues queues, read-only GitHub Actions queue wait and step timings (runner names dropped), stacked PR dependency graphs, merge latency analytics, metadata-only PR Artifacts, and Horizon light and dark themes on Legato UI 1.7.

- [GitHub repo](https://github.com/websanya/pr-horizon)

## AI agents and bots

### drawio-diagrams

An agent skill for creating editable draw.io diagrams. It checks for crossed connectors, overlapping shapes and contrast issues. It supports C4 and UML diagrams and can build entity relationship diagrams from SQL DDL.

- [Landing & docs](https://websanya.github.io/drawio-diagrams/)
- [GitHub repo](https://github.com/websanya/drawio-diagrams)
- [llms.txt](https://websanya.github.io/drawio-diagrams/llms.txt)

### slovobot-pro

A Telegram group bot that makes quote stickers, tracks reputation, runs daily games, posts evening digests and awards 20 chat achievements. Its optional Mini App has stats, a quote quiz, an achievement showcase and admin settings.

- [Landing & docs](https://websanya.github.io/slovobot-pro/)
- [GitHub repo](https://github.com/websanya/slovobot-pro)
- [llms.txt](https://websanya.github.io/slovobot-pro/llms.txt)

### Ironscribe

A Telegram bot for asynchronous D&D 5e games. An AI Dungeon Master narrates scenes while the Rust engine rolls the dice, applies the rules and tracks turns.

- [Landing & docs](https://websanya.github.io/ironscribe/)
- [GitHub repo](https://github.com/websanya/ironscribe)
- [llms.txt](https://websanya.github.io/ironscribe/llms.txt)

### station-suite

Rust services for custom Yandex Station Midi and Lite 2 speakers. Pairs a hardware daemon driving a guarded RGB ring with sunrise (panel_ring=guarded-v1) and a 7-segment clock for weather and European AQI with a 12-tool MCP server (10 in Child profile) offering an M3U8 radio relay, RSS digests, Open-Meteo forecasts, and an optional two-way Telegram pager. Works with station-panel for web control.

- [Landing & docs](https://websanya.github.io/station-suite/)
- [GitHub repo](https://github.com/websanya/station-suite)
- [llms.txt](https://websanya.github.io/station-suite/llms.txt)

### station-panel

Vue 3 and Legato UI web control panel for rooted Yandex Station speakers with Ceramic and Dusk themes. Covers per-speaker message queues, voice routing, guarded RGB ring and clock controls (verified on Midi and Lite 2), journals, music verification, a 15-model catalog, and strict CSP.

- [Landing & docs](https://websanya.github.io/station-panel/)
- [GitHub repo](https://github.com/websanya/station-panel)
- [llms.txt](https://websanya.github.io/station-panel/llms.txt)

### tonearm

Headless Apple Music daemon in Rust that drives official MusicKit JS v3 inside headless Chrome over CDP. Serves Icecast-compatible /live.mp3 and native HTTP FLAC /live.flac streams (sink PCM, avoiding a second lossy encode), semantic REST/SSE, /mcp, and /v1/voice.

- [Landing & docs](https://websanya.github.io/tonearm/)
- [GitHub repo](https://github.com/websanya/tonearm)
- [llms.txt](https://websanya.github.io/tonearm/llms.txt)

### tg-mtproto-rss

Read-only Telegram MTProto-to-RSS 2.0 bridge in Rust built on grammers. Exposes public and private channels over loopback HTTP with an encrypted session file, per-channel TTL cache, and Prometheus metrics.

- [Landing & docs](https://websanya.github.io/tg-mtproto-rss/)
- [GitHub repo](https://github.com/websanya/tg-mtproto-rss)
- [llms.txt](https://websanya.github.io/tg-mtproto-rss/llms.txt)

### tg-raw

Zero-unsafe Rust crate that adds Telegram Bot API 9.2 to 10.5 methods on top of teloxide 0.17 over a shared reqwest client. Covers colored and disabled buttons, ephemeral messages, sendMessageDraft streaming, and chat member tags.

- [GitHub repo](https://github.com/websanya/tg-raw)

## Contributors

People whose pull requests were merged into this catalog.

- [Dmitrii Kopenkin (@kopenkinda)](https://github.com/kopenkinda) ([#1](https://github.com/websanya/websanya.github.io/pull/1), [#2](https://github.com/websanya/websanya.github.io/pull/2), color-slab layout and card assets)
- [Edem Beytullaev (@EdemBey)](https://github.com/EdemBey) ([#9](https://github.com/websanya/websanya.github.io/pull/9), [#10](https://github.com/websanya/websanya.github.io/pull/10), compact mobile header and winter snow on slabs)
