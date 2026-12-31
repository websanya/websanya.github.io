#!/usr/bin/env python3
"""Generate all static HTML, JSON-LD @graph, robots.txt, sitemap index, llms.txt,
Markdown mirrors, site.webmanifest, and 404.html for websanya.github.io.

Usage:
  python3 scripts/build-site.py          # write generated files into site/
  python3 scripts/build-site.py --check  # verify site/ matches generated output (for CI)
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

from media import PROJECTS as MEDIA_PROJECTS

CARD_IMAGES = {slug: (light, dark) for slug, light, dark, _, _ in MEDIA_PROJECTS}

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "site"

ORIGIN = "https://websanya.github.io/"
SUPPORT_URL = "https://boosty.to/websanya"
RU_URL = "https://websanya.github.io/ru/"
LASTMOD = "2026-12-31"

PERSON_ID = "https://websanya.ru/#/schema/person/d2396e7429f1981ab0b746873ae3a117"
EXTERNAL_PROFILES = [
    "https://github.com/websanya",
    "https://t.me/websanya",
    "https://habr.com/ru/users/websanya/",
    "https://contacts.usetech.ru/websanya/",
]
REL_ME_PROFILES = ["https://websanya.ru/", *EXTERNAL_PROFILES]

CSP_POLICY = (
    "default-src 'self'; "
    "script-src 'self'; "
    "style-src 'self'; "
    "font-src 'self'; "
    "img-src 'self' data:; "
    "object-src 'none'; "
    "base-uri 'self'; "
    "form-action 'none';"
)

LLMS_QUOTE = (
    "Catalog of 20 open-source projects by Alexander Goncharov (websanya) in "
    "Rust, Go, Python, and PHP. Covers muOS themes and QA tools, a "
    "cross-platform firewall guard, a GitHub PR dashboard, a smart speaker "
    "web panel, Restic, VPN, Grafana, WordPress ops tools, a draw.io skill, "
    "Telegram bots, and MCP daemons. Static Pages, zero tracking."
)

GROUPS = [
    {"slug": "muos", "icon": "game-controller", "name_en": "muOS handhelds", "name_ru": "Консоли на muOS", "nav_en": "muOS", "nav_ru": "muOS"},
    {"slug": "macos-system", "icon": "laptop", "name_en": "macOS and system tools", "name_ru": "macOS и системные утилиты", "nav_en": "macOS & servers", "nav_ru": "macOS и серверы"},
    {"slug": "ai-bots", "icon": "robot", "name_en": "AI agents and bots", "name_ru": "ИИ-агенты и боты", "nav_en": "AI & bots", "nav_ru": "ИИ и боты"},
]

ICON_DIR = Path(__file__).resolve().parent / "icons"
FONT_DIR = SITE_DIR / "assets" / "fonts"
FONT_FAMILIES = ("Sofia Sans", "Sofia Sans Extra Condensed")
# Google Fonts subset ranges. Latin and Cyrillic cover every character the pages use.
FONT_SUBSETS = {
    "latin": "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD",
    "cyrillic": "U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116",
    "latin-ext": "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF",
    "cyrillic-ext": "U+0460-052F, U+1C80-1C8A, U+20B4, U+2DE0-2DFF, U+A640-A69F, U+FE2E-FE2F",
}


def icon(name: str, cls: str = "icon") -> str:
    """Inline SVG from scripts/icons (Phosphor bold weight, plus GitHub and Telegram brand marks)."""
    svg = (ICON_DIR / f"{name}.svg").read_text().strip()
    return svg.replace("<svg ", f'<svg class="{cls}" aria-hidden="true" ', 1)

PROJECTS = [
    {
        "slug": "muos-neoretro",
        "icon": "palette",
        "span": 7,
        "group": "muos",
        "name_en": "NeoRetro for muOS",
        "name_ru": "NeoRetro для muOS",
        "tags": ["muOS 2601–2612", "5 resolutions", "MIT / GPL-3.0"],
        "tags_ru": ["muOS 2601–2612", "5 разрешений", "MIT / GPL-3.0"],
        "url_en": "https://websanya.github.io/muos-neoretro/",
        "url_ru": "https://websanya.github.io/muos-neoretro/ru/",
        "repo": "https://github.com/websanya/muos-neoretro",
        "llms_txt": "https://websanya.github.io/muos-neoretro/llms.txt",
        "sitemap": "https://websanya.github.io/muos-neoretro/sitemap.xml",
        "desc_en": (
            "Dark and Light theme pair for muOS (MustardOS) 2601 Jacaranda, 2606 Andromeda, and 2612 "
            "Supernova. Separate native layouts for five resolutions (640x480 to 1280x720), a horizontal "
            "Explore carousel, Theme Lab splash palettes on 2612, and firmware-specific Companion archives that "
            "install without SSH. Opaque in-game HUD overlays ship for 2601 and 2606 (2612 dropped them)."
        ),
        "desc_ru": (
            "Пара темной и светлой тем для muOS (MustardOS) 2601 Jacaranda, 2606 Andromeda и 2612 "
            "Supernova. Отдельная нативная верстка под пять разрешений экрана (от 640x480 до 1280x720), "
            "горизонтальная карусель Explore, палитры заставок Theme Lab на 2612 и архивы Companion под "
            "конкретную прошивку, которые ставятся без SSH. Непрозрачные игровые HUD-оверлеи есть для "
            "2601 и 2606 (на 2612 их убрали)."
        ),
        "llms_summary": "Dark and Light themes for muOS 2601 Jacaranda, 2606 Andromeda, and 2612 Supernova with 5 native resolutions, Explore carousel, Theme Lab splash palettes, and firmware-specific Companion archives installed without SSH",
    },
    {
        "slug": "muos-observer",
        "icon": "chart-bar",
        "span": 5,
        "group": "muos",
        "name_en": "muos-observer",
        "name_ru": "muos-observer",
        "tags": ["Go", "SQLite", "MIT"],
        "url_en": "https://websanya.github.io/muos-observer/",
        "url_ru": "https://websanya.github.io/muos-observer/ru/",
        "repo": "https://github.com/websanya/muos-observer",
        "llms_txt": "https://websanya.github.io/muos-observer/llms.txt",
        "sitemap": "https://websanya.github.io/muos-observer/sitemap.xml",
        "desc_en": (
            "Self-hosted playtime and battery tracker for muOS 2606 Andromeda and 2612 Supernova "
            "handhelds, written in Go with SQLite. Adds Battery Lab wake.trace kernel S3 sleep "
            "analysis, 1080x1350 summary cards, RetroAchievements sync, Home Assistant MQTT "
            "auto-discovery, and Prometheus, Grafana, Zabbix, and Loki exports with no telemetry writes "
            "to microSD."
        ),
        "desc_ru": (
            "Серверный трекер игрового времени и батареи для консолей на muOS 2606 Andromeda и 2612 "
            "Supernova (Go и SQLite). Добавляет анализ сна Battery Lab по wake.trace (сон ядра S3), "
            "карточки 1080x1350, RetroAchievements, автообнаружение Home Assistant MQTT и метрики в "
            "Prometheus, Grafana, Zabbix и Loki без записи телеметрии на microSD."
        ),
        "llms_summary": "Self-hosted Go playtime tracker for muOS 2606 Andromeda and 2612 Supernova with Battery Lab wake.trace kernel S3 sleep analysis, 1080x1350 summary cards, RetroAchievements sync, Home Assistant MQTT auto-discovery, and Prometheus, Grafana, Zabbix, and Loki exports with no telemetry writes to microSD",
    },
    {
        "slug": "muos-theme-lint",
        "icon": "seal-check",
        "span": 5,
        "group": "muos",
        "name_en": "muos-theme-lint",
        "name_ru": "muos-theme-lint",
        "tags": ["Python CLI", "GitHub Action", "MIT"],
        "url_en": "https://github.com/websanya/muos-theme-lint",
        "url_ru": "https://github.com/websanya/muos-theme-lint",
        "repo": "https://github.com/websanya/muos-theme-lint",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "Checks muOS 2606 and 2612 Supernova theme configs for INI/JSON scheme load order, Theme "
            "Lab splash files, and PlutoSVG glyph compatibility. Runs as a zero-dependency Python CLI "
            "and GitHub Action."
        ),
        "desc_ru": (
            "Проверяет конфиги тем muOS 2606 и 2612 Supernova на порядок загрузки INI/JSON-схем, файлы "
            "заставок Theme Lab и совместимость глифов PlutoSVG. Работает как Python CLI и GitHub "
            "Action без зависимостей."
        ),
        "llms_summary": "Static validator for muOS 2606 and 2612 Supernova theme configs checking INI/JSON scheme load order, Theme Lab splash files, and PlutoSVG glyph compatibility as a zero-dependency Python CLI and GitHub Action",
    },
    {
        "slug": "muos-device-lab",
        "icon": "flask",
        "span": 7,
        "group": "muos",
        "name_en": "muos-device-lab",
        "name_ru": "muos-device-lab",
        "tags": ["Python 3.12+", "E2E QA", "MIT"],
        "url_en": "https://github.com/websanya/muos-device-lab",
        "url_ru": "https://github.com/websanya/muos-device-lab",
        "repo": "https://github.com/websanya/muos-device-lab",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "Remote E2E QA harness for muOS handhelds over SSH on Python 3.12+ with no third-party "
            "packages. Injects input via evemu-event and grabs screenshots via screen.sh (verified on "
            "Anbernic RG40XX H across muOS 2606 and 2612; audiocodec volume and read-only USB controller "
            "snapshots verified on 2612)."
        ),
        "desc_ru": (
            "Стенд на Python 3.12+ без сторонних пакетов для удаленных E2E-тестов консолей muOS по SSH. "
            "Отправляет нажатия через evemu-event и снимает экран через screen.sh (проверен на Anbernic "
            "RG40XX H под muOS 2606 и 2612; громкость audiocodec и read-only снимки USB-контроллеров "
            "проверены на 2612)."
        ),
        "llms_summary": "Dependency-free Python 3.12+ remote E2E QA harness for muOS handhelds over SSH via evemu-event, screen.sh, audiocodec volume reads, and read-only USB controller snapshots, verified on Anbernic RG40XX H across muOS 2606 and 2612",
    },
    {
        "slug": "throne-sentinel",
        "icon": "castle-turret",
        "span": 8,
        "group": "macos-system",
        "name_en": "throne-sentinel",
        "name_ru": "throne-sentinel",
        "tags": ["Rust", "PF / WFP / nftables", "MIT"],
        "url_en": "https://websanya.github.io/throne-sentinel/",
        "url_ru": "https://websanya.github.io/throne-sentinel/ru/",
        "repo": "https://github.com/websanya/throne-sentinel",
        "llms_txt": "https://websanya.github.io/throne-sentinel/llms.txt",
        "sitemap": "https://websanya.github.io/throne-sentinel/sitemap.xml",
        "desc_en": (
            "Fail-closed firewall guard for Throne headless on macOS (PF), Windows (WFP), and Linux "
            "(nftables). Cuts external traffic if the tunnel drops. Includes a tray controller, localhost "
            "Battle-Card UI, CLI, and SHA-256 verified updater in Rust without Electron."
        ),
        "desc_ru": (
            "Страж файрвола для Throne headless на macOS (PF), Windows (WFP) и Linux (nftables). Блокирует "
            "внешний трафик при падении туннеля (fail-closed). В комплекте иконка в трее, локальная панель "
            "Battle-Card, CLI и апдейтер с проверкой SHA-256 на Rust без Electron."
        ),
        "llms_summary": "Rust fail-closed firewall guard (macOS PF, Windows WFP, Linux nftables), tray controller, localhost Battle-Card UI, CLI, and SHA-256 verified updater for Throne headless",
    },
    {
        "slug": "homebrew-tap",
        "icon": "beer-stein",
        "span": 4,
        "group": "macos-system",
        "name_en": "homebrew-tap",
        "name_ru": "homebrew-tap",
        "tags": ["Ruby", "Homebrew", "MIT"],
        "url_en": "https://github.com/websanya/homebrew-tap",
        "url_ru": "https://github.com/websanya/homebrew-tap",
        "repo": "https://github.com/websanya/homebrew-tap",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "My Homebrew tap for macOS CLI and menu-bar tools. Currently distributes throne-sentinel "
            "(brew install websanya/tap/throne-sentinel)."
        ),
        "desc_ru": (
            "Мой Homebrew-tap для утилит под macOS. Сейчас через него ставится throne-sentinel "
            "(brew install websanya/tap/throne-sentinel)."
        ),
        "llms_summary": "Homebrew tap for websanya tools, for now shipping only throne-sentinel via brew install websanya/tap/throne-sentinel",
    },
    {
        "slug": "scoop-bucket",
        "icon": "package",
        "span": 4,
        "group": "macos-system",
        "name_en": "scoop-bucket",
        "name_ru": "scoop-bucket",
        "tags": ["JSON", "Scoop", "Windows", "MIT"],
        "url_en": "https://github.com/websanya/scoop-bucket",
        "url_ru": "https://github.com/websanya/scoop-bucket",
        "repo": "https://github.com/websanya/scoop-bucket",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "My Scoop bucket for Windows CLI and tray tools. Currently distributes throne-sentinel "
            "(scoop install websanya/throne-sentinel)."
        ),
        "desc_ru": (
            "Мой Scoop-bucket для утилит под Windows. Сейчас через него ставится throne-sentinel "
            "(scoop install websanya/throne-sentinel)."
        ),
        "llms_summary": "Scoop bucket for websanya Windows tools, currently shipping throne-sentinel via scoop install websanya/throne-sentinel",
    },
    {
        "slug": "backup-proof",
        "icon": "hard-drives",
        "span": 4,
        "group": "macos-system",
        "name_en": "backup-proof",
        "name_ru": "backup-proof",
        "tags": ["Python 3.12+", "Restic", "Prometheus", "MIT"],
        "url_en": "https://websanya.github.io/backup-proof/",
        "url_ru": "https://websanya.github.io/backup-proof/ru/",
        "repo": "https://github.com/websanya/backup-proof",
        "llms_txt": "https://websanya.github.io/backup-proof/llms.txt",
        "sitemap": "https://websanya.github.io/backup-proof/sitemap.xml",
        "desc_en": (
            "Python 3.12+ CLI with no external dependencies. Checks Restic snapshot age, verifies required "
            "files inside the latest backup, and catches local config drift. Writes JSON, Prometheus "
            "textfile metrics, and no-redirect Healthchecks pings."
        ),
        "desc_ru": (
            "CLI-утилита на Python 3.12+ без внешних зависимостей. Проверяет свежесть снимков Restic, "
            "ищет обязательные файлы внутри последнего бэкапа и ловит расхождения локальных конфигов. "
            "Пишет JSON, метрики Prometheus textfile и пинги Healthchecks без редиректов."
        ),
        "llms_summary": "Zero-dependency Python 3.12+ CLI verifying Restic snapshot freshness, required files inside the snapshot, and local config drift with JSON, Prometheus textfile, and Healthchecks outputs",
    },
    {
        "slug": "fleet-vpn-telemetry",
        "icon": "pulse",
        "span": 4,
        "group": "macos-system",
        "name_en": "fleet-vpn-telemetry",
        "name_ru": "fleet-vpn-telemetry",
        "tags": ["Python 3.12+", "WireGuard / AWG", "VLESS / TrustTunnel", "MIT"],
        "url_en": "https://websanya.github.io/fleet-vpn-telemetry/",
        "url_ru": "https://websanya.github.io/fleet-vpn-telemetry/ru/",
        "repo": "https://github.com/websanya/fleet-vpn-telemetry",
        "llms_txt": "https://websanya.github.io/fleet-vpn-telemetry/llms.txt",
        "sitemap": "https://websanya.github.io/fleet-vpn-telemetry/sitemap.xml",
        "desc_en": (
            "Collects per-client VPN telemetry across WireGuard, AmneziaWG, Xray/VLESS, and TrustTunnel "
            "on Python 3.12+ with zero dependencies. Splits direct and relay traffic paths and writes "
            "JSON, Zabbix LLD, and Prometheus textfile metrics."
        ),
        "desc_ru": (
            "Собирает поклиентскую телеметрию WireGuard, AmneziaWG, Xray/VLESS и TrustTunnel на "
            "Python 3.12+ без сторонних пакетов. Разделяет прямые и транзитные маршруты, выгружает "
            "JSON, Zabbix LLD и метрики Prometheus textfile."
        ),
        "llms_summary": "Zero-dependency Python 3.12+ collector normalizing per-client VPN telemetry across WireGuard, AmneziaWG, Xray/VLESS, and TrustTunnel with JSON, Zabbix LLD, and Prometheus textfile outputs",
    },
    {
        "slug": "grafana-dashboard-linter",
        "icon": "gauge",
        "span": 4,
        "group": "macos-system",
        "name_en": "grafana-dashboard-linter",
        "name_ru": "grafana-dashboard-linter",
        "tags": ["Python 3.12+", "Grafana", "GitHub Action", "SARIF", "MIT"],
        "url_en": "https://websanya.github.io/grafana-dashboard-linter/",
        "url_ru": "https://websanya.github.io/grafana-dashboard-linter/ru/",
        "repo": "https://github.com/websanya/grafana-dashboard-linter",
        "llms_txt": "https://websanya.github.io/grafana-dashboard-linter/llms.txt",
        "sitemap": "https://websanya.github.io/grafana-dashboard-linter/sitemap.xml",
        "desc_en": (
            "Static linter for Grafana dashboard JSON on Python 3.12+ with no dependencies (CLI, GitHub "
            "Action, and pre-commit hook). Flags broken /d/<uid> links, gridPos overlaps, bad datasources, "
            "Light/Dark contrast issues, and optional 390px mobile rules in SARIF 2.1.0."
        ),
        "desc_ru": (
            "Статический линтер JSON-дашбордов Grafana на Python 3.12+ без зависимостей (CLI, GitHub "
            "Action и pre-commit хук). Ловит битые ссылки /d/<uid>, наложения gridPos, ошибки датасорсов, "
            "проблемы контраста Light/Dark и мобильные правила 390px с отчетом в SARIF 2.1.0."
        ),
        "llms_summary": "Zero-dependency Python 3.12+ static linter, GitHub Action, and pre-commit hook for Grafana dashboard JSON with broken link, gridPos, Light/Dark contrast, mobile 390px rules, and SARIF 2.1.0 output",
    },
    {
        "slug": "zen-toolkit",
        "icon": "sliders-horizontal",
        "span": 4,
        "group": "macos-system",
        "name_en": "zen-toolkit",
        "name_ru": "zen-toolkit",
        "tags": ["PHP 8.0+", "WordPress 6.0+", "CSP / Markdown", "GPL-2.0+"],
        "tags_ru": ["PHP 8.0+", "WordPress 6.0+", "CSP / Markdown", "GPL-2.0+"],
        "url_en": "https://websanya.github.io/zen-toolkit/",
        "url_ru": "https://websanya.github.io/zen-toolkit/ru/",
        "repo": "https://github.com/websanya/zen-toolkit",
        "llms_txt": "https://websanya.github.io/zen-toolkit/llms.txt",
        "sitemap": "https://websanya.github.io/zen-toolkit/sitemap.xml",
        "desc_en": (
            "Modular WordPress plugin with 20 toggleable tweaks across security, speed, markup, and "
            "content. Adds X-Zen-CSP script hashing for nginx, Markdown and llms.txt endpoints, DNT/GPC "
            "analytics, WebP delivery, and SHA-256 verified GitHub Releases updates."
        ),
        "desc_ru": (
            "Модульный плагин WordPress с 20 переключаемыми модулями для безопасности, скорости, разметки "
            "и текстов. Добавляет хеши X-Zen-CSP для nginx, Markdown и llms.txt, аналитику с DNT/GPC, "
            "отдачу WebP и обновления из GitHub Releases с проверкой SHA-256."
        ),
        "llms_summary": "Modular WordPress plugin with 20 toggleable tweaks for nginx X-Zen-CSP hashing, Markdown and llms.txt endpoints, DNT/GPC analytics, WebP delivery, and SHA-256 verified GitHub Releases updates",
    },
    {
        "slug": "pr-horizon",
        "icon": "git-pull-request",
        "span": 4,
        "group": "macos-system",
        "name_en": "PR Horizon",
        "name_ru": "PR Horizon",
        "tags": ["Rust / Axum", "Nuxt 4 PWA", "SQLite", "MIT"],
        "tags_ru": ["Rust / Axum", "Nuxt 4 PWA", "SQLite", "MIT"],
        "url_en": "https://github.com/websanya/pr-horizon",
        "url_ru": "https://github.com/websanya/pr-horizon",
        "repo": "https://github.com/websanya/pr-horizon",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "Self-hosted GitHub PR and issues dashboard in Rust, Nuxt 4, and SQLite. Combines PR "
            "and issues in a unified Inbox with Maintainer, My PRs, and My Issues queues, read-only "
            "GitHub Actions queue wait and step timings (runner names dropped), stacked PR "
            "dependency graphs, merge latency analytics, metadata-only PR Artifacts, and Horizon "
            "light and dark themes on Legato UI 1.7."
        ),
        "desc_ru": (
            "Self-hosted дашборд PR и issues для GitHub на Rust, Nuxt 4 и SQLite. Общий Inbox "
            "объединяет очереди Maintainer, My PRs и My Issues, показывает время ожидания и шаги "
            "Actions (без имен раннеров), строит граф зависимостей стеков PR, считает время до "
            "мержа и читает метаданные PR Artifacts без тел. Включает светлую и темную темы "
            "Horizon на Legato UI 1.7."
        ),
        "llms_summary": "Self-hosted GitHub PR and issues dashboard in Rust, Nuxt 4, and SQLite with unified Inbox, Maintainer, My PRs, and My Issues queues, read-only Actions queue wait and step timings, stacked PR dependency graphs, merge latency analytics, metadata-only PR Artifacts, and Horizon light and dark themes on Legato UI 1.7",
    },
    {
        "slug": "drawio-diagrams",
        "icon": "flow-arrow",
        "span": 4,
        "group": "ai-bots",
        "name_en": "drawio-diagrams",
        "name_ru": "drawio-diagrams",
        "tags": ["Agent skill", "draw.io", "Python", "MIT"],
        "tags_ru": ["Навык для агентов", "draw.io", "Python", "MIT"],
        "url_en": "https://websanya.github.io/drawio-diagrams/",
        "url_ru": "https://websanya.github.io/drawio-diagrams/ru/",
        "repo": "https://github.com/websanya/drawio-diagrams",
        "llms_txt": "https://websanya.github.io/drawio-diagrams/llms.txt",
        "sitemap": "https://websanya.github.io/drawio-diagrams/sitemap.xml",
        "desc_en": (
            "An agent skill for creating editable draw.io diagrams. It checks for crossed connectors, "
            "overlapping shapes and contrast issues. It supports C4 and UML diagrams and can build "
            "entity relationship diagrams from SQL DDL."
        ),
        "desc_ru": (
            "Навык для ИИ-агентов, который создает редактируемые схемы в draw.io. Проверяет пересечения "
            "линий, наложения блоков и контраст. Поддерживает C4, UML и построение ER-диаграмм по SQL DDL."
        ),
        "llms_summary": "Agent skill for editable draw.io diagrams (C4, UML sequence, ER from SQL DDL, DFD, workflows and slides) with checks for crossed connectors, overlapping shapes and contrast",
    },
    {
        "slug": "slovobot-pro",
        "icon": "chat-centered-text",
        "span": 4,
        "group": "ai-bots",
        "name_en": "slovobot-pro",
        "name_ru": "slovobot-pro",
        "tags": ["Rust", "PostgreSQL 19", "Telegram bot", "MIT"],
        "tags_ru": ["Rust", "PostgreSQL 19", "Telegram-бот", "MIT"],
        "url_en": "https://websanya.github.io/slovobot-pro/",
        "url_ru": "https://websanya.github.io/slovobot-pro/ru/",
        "repo": "https://github.com/websanya/slovobot-pro",
        "llms_txt": "https://websanya.github.io/slovobot-pro/llms.txt",
        "sitemap": "https://websanya.github.io/slovobot-pro/sitemap.xml",
        "desc_en": (
            "A Telegram group bot that makes quote stickers, tracks reputation, runs daily games, "
            "posts evening digests and awards 20 chat achievements. Its optional Mini App has stats, "
            "a quote quiz, an achievement showcase and admin settings."
        ),
        "desc_ru": (
            "Telegram-бот для групповых чатов делает стикеры с цитатами, ведет репутацию, устраивает "
            "игры дня, присылает вечерние сводки и выдает 20 достижений. В Mini App, который включает "
            "владелец бота, есть статистика, квиз по цитатам, витрина достижений и настройки администратора."
        ),
        "llms_summary": "Telegram group bot in Rust with quote stickers, reputation, daily games, evening digests, 20 chat achievements and an optional Mini App with stats, a quote quiz, an achievement showcase and admin settings",
    },
    {
        "slug": "ironscribe",
        "icon": "scroll",
        "span": 4,
        "group": "ai-bots",
        "name_en": "Ironscribe",
        "name_ru": "Ironscribe",
        "tags": ["Rust", "D&D 5e", "Telegram bot", "MIT / Apache-2.0"],
        "tags_ru": ["Rust", "D&D 5e", "Telegram-бот", "MIT / Apache-2.0"],
        "url_en": "https://websanya.github.io/ironscribe/",
        "url_ru": "https://websanya.github.io/ironscribe/ru/",
        "repo": "https://github.com/websanya/ironscribe",
        "llms_txt": "https://websanya.github.io/ironscribe/llms.txt",
        "sitemap": "https://websanya.github.io/ironscribe/sitemap.xml",
        "desc_en": (
            "A Telegram bot for asynchronous D&D 5e games. An AI Dungeon Master narrates scenes "
            "while the Rust engine rolls the dice, applies the rules and tracks turns."
        ),
        "desc_ru": (
            "Telegram-бот для асинхронных партий в D&D 5e. ИИ-мастер описывает сцены, а движок на Rust "
            "бросает кубики, применяет правила и следит за очередностью ходов."
        ),
        "llms_summary": "Self-hosted Telegram bot for asynchronous D&D 5e games. An AI Dungeon Master narrates scenes and the Rust engine handles dice rolls, rules, turn windows and PNG battlemaps",
    },
    {
        "slug": "station-suite",
        "icon": "speaker-hifi",
        "span": 4,
        "group": "ai-bots",
        "name_en": "station-suite",
        "name_ru": "station-suite",
        "tags": ["Rust", "MCP", "Smart speaker", "MIT / Apache-2.0"],
        "tags_ru": ["Rust", "MCP", "Умные колонки", "MIT / Apache-2.0"],
        "url_en": "https://websanya.github.io/station-suite/",
        "url_ru": "https://websanya.github.io/station-suite/ru/",
        "repo": "https://github.com/websanya/station-suite",
        "llms_txt": "https://websanya.github.io/station-suite/llms.txt",
        "sitemap": "https://websanya.github.io/station-suite/sitemap.xml",
        "desc_en": (
            "Rust services for custom Yandex Station Midi and Lite 2 speakers. Pairs a hardware daemon "
            "driving a guarded RGB ring with sunrise (panel_ring=guarded-v1) and a 7-segment clock for "
            "weather and European AQI with a 12-tool MCP server (10 in Child profile) offering an M3U8 "
            "radio relay, RSS digests, Open-Meteo forecasts, and an optional two-way Telegram pager. "
            "Works with station-panel for web control."
        ),
        "desc_ru": (
            "Набор Rust-сервисов для кастомных Яндекс Станций Миди и Лайт 2. Включает демон железа "
            "с защищенным RGB-кольцом и рассветом (panel_ring=guarded-v1) и 7-сегментными часами "
            "погоды и европейского AQI, а также MCP-сервер на 12 инструментов (10 в профиле Child) "
            "с M3U8-релеем радио, RSS-дайджестами, прогнозами Open-Meteo и опциональным двусторонним "
            "Telegram-пейджером. Работает в паре с веб-панелью station-panel."
        ),
        "llms_summary": "Rust workspace for Yandex Station Midi and Lite 2 with a hardware daemon (guarded RGB ring with sunrise, 7-segment weather and AQI clock), a 12-tool MCP server (10 in Child profile) with M3U8 radio relay, RSS digests, and optional two-way Telegram pager, paired with station-panel",
    },
    {
        "slug": "station-panel",
        "icon": "monitor",
        "span": 4,
        "group": "ai-bots",
        "name_en": "station-panel",
        "name_ru": "station-panel",
        "tags": ["Vue 3 / Legato UI", "Python 3.12+", "Smart speaker", "MIT"],
        "tags_ru": ["Vue 3 / Legato UI", "Python 3.12+", "Умные колонки", "MIT"],
        "url_en": "https://websanya.github.io/station-panel/",
        "url_ru": "https://websanya.github.io/station-panel/ru/",
        "repo": "https://github.com/websanya/station-panel",
        "llms_txt": "https://websanya.github.io/station-panel/llms.txt",
        "sitemap": "https://websanya.github.io/station-panel/sitemap.xml",
        "desc_en": (
            "Vue 3 and Legato UI web control panel for rooted Yandex Station speakers with Ceramic and "
            "Dusk themes. Covers per-speaker message queues, voice routing, guarded RGB ring and clock "
            "controls (verified on Midi and Lite 2), journals, music verification, a 15-model catalog, "
            "and strict CSP."
        ),
        "desc_ru": (
            "Веб-панель на Vue 3 и Legato UI для рутованных Яндекс Станций с темами Ceramic и Dusk. "
            "Включает очередь сообщений для каждой колонки, маршрутизацию голоса, защищенное "
            "RGB-кольцо и часы (проверены на Миди и Лайт 2), журналы, проверку музыки, каталог из "
            "15 моделей и строгий CSP."
        ),
        "llms_summary": "Vue 3 and Legato UI web control panel for rooted Yandex Station speakers with Ceramic and Dusk themes, guarded RGB ring and clock (Midi, Lite 2), journals, music verification, 15-model catalog, and strict CSP",
    },
    {
        "slug": "tonearm",
        "icon": "vinyl-record",
        "span": 4,
        "group": "ai-bots",
        "name_en": "tonearm",
        "name_ru": "tonearm",
        "tags": ["Rust", "Apple Music", "MCP", "Apache-2.0"],
        "tags_ru": ["Rust", "Apple Music", "MCP", "Apache-2.0"],
        "url_en": "https://websanya.github.io/tonearm/",
        "url_ru": "https://websanya.github.io/tonearm/ru/",
        "repo": "https://github.com/websanya/tonearm",
        "llms_txt": "https://websanya.github.io/tonearm/llms.txt",
        "sitemap": "https://websanya.github.io/tonearm/sitemap.xml",
        "desc_en": (
            "Headless Apple Music daemon in Rust that drives official MusicKit JS v3 inside headless "
            "Chrome over CDP. Serves Icecast-compatible /live.mp3 and native HTTP FLAC /live.flac "
            "streams (sink PCM, avoiding a second lossy encode), semantic REST/SSE, /mcp, and /v1/voice."
        ),
        "desc_ru": (
            "Демон Apple Music на Rust, который крутит официальный MusicKit JS v3 в безголовом Chrome "
            "через CDP. Раздает Icecast-совместимый /live.mp3 и нативный HTTP FLAC /live.flac "
            "(sink PCM без второго lossy-кодирования), REST/SSE API, /mcp и вебхук /v1/voice."
        ),
        "llms_summary": "Headless Rust Apple Music daemon with /live.mp3 and /live.flac streams (sink PCM), semantic REST/SSE, built-in MCP server, and fast voice webhook over Chrome CDP and MusicKit JS v3",
    },
    {
        "slug": "tg-mtproto-rss",
        "icon": "rss",
        "span": 6,
        "group": "ai-bots",
        "name_en": "tg-mtproto-rss",
        "name_ru": "tg-mtproto-rss",
        "tags": ["Rust", "MTProto", "RSS", "MIT / Apache-2.0"],
        "tags_ru": ["Rust", "MTProto", "RSS", "MIT / Apache-2.0"],
        "url_en": "https://websanya.github.io/tg-mtproto-rss/",
        "url_ru": "https://websanya.github.io/tg-mtproto-rss/ru/",
        "repo": "https://github.com/websanya/tg-mtproto-rss",
        "llms_txt": "https://websanya.github.io/tg-mtproto-rss/llms.txt",
        "sitemap": "https://websanya.github.io/tg-mtproto-rss/sitemap.xml",
        "desc_en": (
            "Read-only Telegram MTProto-to-RSS 2.0 bridge in Rust built on grammers. Exposes public and "
            "private channels over loopback HTTP with an encrypted session file, per-channel TTL cache, "
            "and Prometheus metrics."
        ),
        "desc_ru": (
            "Read-only мост из Telegram MTProto в RSS 2.0 на Rust и библиотеке grammers. Отдает ленты "
            "публичных и приватных каналов по локальному HTTP, шифрует файл сессии на диске, кэширует "
            "посты с TTL на канал и экспортирует метрики Prometheus."
        ),
        "llms_summary": "Read-only Rust Telegram MTProto-to-RSS 2.0 bridge on grammers for public and private channels over loopback HTTP with encrypted session and Prometheus metrics",
    },
    {
        "slug": "tg-raw",
        "icon": "code",
        "span": 6,
        "group": "ai-bots",
        "name_en": "tg-raw",
        "name_ru": "tg-raw",
        "tags": ["Rust crate", "Bot API 10.5", "teloxide", "MIT"],
        "tags_ru": ["Rust-крейт", "Bot API 10.5", "teloxide", "MIT"],
        "url_en": "https://github.com/websanya/tg-raw",
        "url_ru": "https://github.com/websanya/tg-raw",
        "repo": "https://github.com/websanya/tg-raw",
        "llms_txt": "",
        "sitemap": "",
        "desc_en": (
            "Zero-unsafe Rust crate that adds Telegram Bot API 9.2 to 10.5 methods on top of teloxide 0.17 "
            "over a shared reqwest client. Covers colored and disabled buttons, ephemeral messages, "
            "sendMessageDraft streaming, and chat member tags."
        ),
        "desc_ru": (
            "Rust-крейт без unsafe, который добавляет свежие методы Telegram Bot API 9.2-10.5 поверх "
            "teloxide 0.17 через общий клиент reqwest. Поддерживает цветные и неактивные кнопки, "
            "исчезающие сообщения, стриминг черновиков sendMessageDraft и теги участников чата."
        ),
        "llms_summary": "Zero-unsafe Rust crate extending teloxide 0.17 with Telegram Bot API 9.2-10.5 features (colored and disabled buttons, ephemeral messages, sendMessageDraft, chat member tags) over a shared reqwest client",
    },
]

PAGES_COUNT = sum(1 for p in PROJECTS if p["url_en"] != p["repo"])

# Human contributors only. The owner and bots are not listed.
CONTRIBUTORS = {
    "en": [
        {
            "name": "Dmitrii Kopenkin",
            "url": "https://github.com/kopenkinda",
            "handle": "@kopenkinda",
            "prs": [
                (1, "https://github.com/websanya/websanya.github.io/pull/1"),
                (2, "https://github.com/websanya/websanya.github.io/pull/2"),
            ],
            "note": "color-slab layout and card assets",
        },
        {
            "name": "Edem Beytullaev",
            "url": "https://github.com/EdemBey",
            "handle": "@EdemBey",
            "prs": [
                (9, "https://github.com/websanya/websanya.github.io/pull/9"),
                (10, "https://github.com/websanya/websanya.github.io/pull/10"),
            ],
            "note": "compact mobile header and winter snow on slabs",
        },
    ],
    "ru": [
        {
            "name": "Дмитрий Копенкин",
            "url": "https://github.com/kopenkinda",
            "handle": "@kopenkinda",
            "prs": [
                (1, "https://github.com/websanya/websanya.github.io/pull/1"),
                (2, "https://github.com/websanya/websanya.github.io/pull/2"),
            ],
            "note": "плиточная сетка каталога и карточки",
        },
        {
            "name": "Эдем Бейтуллаев",
            "url": "https://github.com/EdemBey",
            "handle": "@EdemBey",
            "prs": [
                (9, "https://github.com/websanya/websanya.github.io/pull/9"),
                (10, "https://github.com/websanya/websanya.github.io/pull/10"),
            ],
            "note": "компактная мобильная шапка и зимний снег на карточках",
        },
    ],
}

COPY = {
    "en": {
        "title": "websanya Open Source | muOS, Rust, Go & Python Projects",
        "description": (
            "Open-source tools by Alexander Goncharov (websanya) for muOS handhelds, macOS/Windows/Linux "
            "firewalls, VPN and Restic ops, Telegram bots, and MCP agents."
        ),
        "og_alt": (
            "websanya Open Source hub with 20 projects across muOS handhelds, cross-platform Rust and "
            "Python system tools, Telegram bots, and MCP servers"
        ),
        "skip": "Skip to main content",
        "eyebrow": "Alexander Goncharov",
        # Plain strings are text; (chip, href, label) tuples become colored chip links.
        "h1": (
            "I build tools for ", ("muos", "#group-muos", "muOS handhelds"), ", ",
            ("macos-system", "#group-macos-system", "macOS & servers"), ", and ", ("ai-bots", "#group-ai-bots", "AI agents & bots"),
            ". All ", ("github", "https://github.com/websanya", "open source on GitHub"),
            ".",
        ),
        "lead": (
            "These are the projects I build for my handhelds, home servers and day-to-day engineering work. "
            "Each project links to its source code and setup instructions."
        ),
        "cta_site": "websanya.ru",
        "support": "Support me on Boosty",
        "support_note": "Your support helps me test on real hardware and pay for the APIs my bots use.",
        "group_nav_label": "Primary navigation",
        "aria_language": "Language",
        "aria_theme": "Theme",
        "aria_footer": "Links",
        "group_projects": "projects",
        "link_landing": "Landing & docs",
        "link_repo": "GitHub repo",
        "link_llms": "llms.txt",
        "section_index": "Machine-readable endpoints",
        "index_items": [
            ("Root llms.txt", "llms.txt", "structured directory of projects and canonical links for AI tools"),
            ("Sitemap index", "sitemap.xml", f"aggregated XML sitemap covering the hub and all {PAGES_COUNT} project sites"),
            ("Markdown mirror (EN)", "index.md", "plain Markdown copy of this page"),
            ("Author llms.txt", "https://websanya.ru/llms.txt", "primary identity, consulting, and writing index on websanya.ru"),
        ],
        "theme_system": "Auto",
        "theme_light": "Light",
        "theme_dark": "Dark",
        "section_contributors": "Contributors",
        "contributors_note": "People whose pull requests were merged into this catalog.",
        "footer_copy": "Alexander Goncharov (websanya).",
        "footer_design_prefix": "Design by ",
        "footer_design_name": "Dmitrii Kopenkin",
    },
    "ru": {
        "title": "Открытые проекты websanya | muOS, Rust, Go и Python",
        "description": (
            "Открытые проекты Александра Гончарова (websanya) для консолей muOS, файрволов "
            "macOS/Windows/Linux, мониторинга VPN и Restic, ботов Telegram и MCP-агентов."
        ),
        "og_alt": (
            "Каталог 20 открытых проектов websanya для консолей muOS, системных утилит "
            "macOS/Windows/Linux, ботов Telegram и MCP-агентов"
        ),
        "skip": "Перейти к основному содержимому",
        "eyebrow": "Александр Гончаров",
        "h1": (
            "Делаю инструменты для ", ("muos", "#group-muos", "консолей на muOS"), ", ",
            ("macos-system", "#group-macos-system", "macOS и серверов"), " и ", ("ai-bots", "#group-ai-bots", "ИИ-агентов и ботов"),
            ". Все исходники ", ("github", "https://github.com/websanya", "на GitHub"),
            ".",
        ),
        "lead": (
            "Здесь собраны мои проекты для портативных консолей, домашних серверов и повседневной работы. "
            "У каждого проекта есть ссылка на исходный код и инструкция по запуску."
        ),
        "cta_site": "websanya.ru",
        "support": "Поддержать на Boosty",
        "support_note": "С вашей помощью я покупаю устройства для тестов и оплачиваю API для ботов.",
        "group_nav_label": "Основная навигация",
        "aria_language": "Язык",
        "aria_theme": "Тема",
        "aria_footer": "Ссылки",
        "group_projects": "проекта",
        "link_landing": "Сайт и описание",
        "link_repo": "Репозиторий GitHub",
        "link_llms": "llms.txt",
        "section_index": "Машиночитаемые индексы",
        "index_items": [
            ("Корневой llms.txt", "../llms.txt", "структурированный каталог проектов и канонических ссылок для ИИ"),
            ("Индекс карт сайта", "../sitemap.xml", f"карты сайта для каталога и всех {PAGES_COUNT} сайтов проектов"),
            ("Markdown-зеркало (RU)", "index.md", "чистая текстовая версия этой страницы"),
            ("llms.txt автора", "https://websanya.ru/llms.txt", "основной профиль, статьи и консультации на websanya.ru"),
        ],
        "theme_system": "Авто",
        "theme_light": "Светлая",
        "theme_dark": "Темная",
        "section_contributors": "Участники",
        "contributors_note": "Разработчики, чьи пулреквесты вошли в код этого каталога.",
        "footer_copy": "Александр Гончаров (websanya).",
        "footer_design_prefix": "Дизайн ",
        "footer_design_name": "Дмитрия Копенкина",
    },
}


def e(val: str) -> str:
    return html.escape(str(val), quote=True)


_SINGLE_LETTER_RU = re.compile(r"(?<!\w)([вксоуиаяВКСОУИАЯ]) (?=\S)")


def plain_ascii_spaces(val: str) -> str:
    return str(val).replace("\u00a0", " ").replace("\u202f", " ")


def nbsp_ru(val: str) -> str:
    return _SINGLE_LETTER_RU.sub("\\1\u00a0", str(val))


def projects_in_group(slug: str) -> list[dict]:
    return [proj for proj in PROJECTS if proj["group"] == slug]


def format_project_count(n: int, is_ru: bool) -> str:
    if not is_ru:
        return f"{n} {'project' if n == 1 else 'projects'}"
    if n % 10 == 1 and n % 100 != 11:
        word = "проект"
    elif 2 <= n % 10 <= 4 and not (12 <= n % 100 <= 14):
        word = "проекта"
    else:
        word = "проектов"
    return f"{n} {word}"


def build_json_ld(lang: str) -> str:
    is_ru = lang == "ru"
    c = COPY[lang]
    page_url = RU_URL if is_ru else ORIGIN
    og_img = f"{ORIGIN}og-image-ru.png" if is_ru else f"{ORIGIN}og-image.png"
    person_name = "Александр Гончаров" if is_ru else "Alexander Goncharov"
    all_names = ["websanya", "Александр Гончаров", "Alexander Goncharov", "Вебсаня"]
    alt_names = [n for n in all_names if n != person_name]

    item_list = []
    for idx, proj in enumerate(PROJECTS, start=1):
        item_list.append(
            {
                "@type": "ListItem",
                "position": idx,
                "item": {
                    "@type": "SoftwareSourceCode",
                    "name": proj["name_ru"] if is_ru else proj["name_en"],
                    "description": proj["desc_ru"] if is_ru else proj["desc_en"],
                    "url": proj["url_ru"] if is_ru else proj["url_en"],
                    "codeRepository": proj["repo"],
                    "author": {"@id": PERSON_ID},
                },
            }
        )

    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "@id": PERSON_ID,
                "name": person_name,
                "alternateName": alt_names,
                "jobTitle": "Deputy CTO",
                "url": "https://websanya.ru/",
                "sameAs": EXTERNAL_PROFILES,
            },
            {
                "@type": "WebSite",
                "@id": f"{ORIGIN}#website",
                "url": ORIGIN,
                "name": "websanya Open Source",
                "alternateName": "websanya.github.io",
                "inLanguage": ["en", "ru"],
                "author": {"@id": PERSON_ID},
            },
            {
                "@type": "CollectionPage",
                "@id": f"{page_url}#webpage",
                "url": page_url,
                "name": plain_ascii_spaces(c["title"]),
                "description": plain_ascii_spaces(c["description"]),
                "inLanguage": "ru" if is_ru else "en",
                "dateModified": LASTMOD,
                "isPartOf": {"@id": f"{ORIGIN}#website"},
                "author": {"@id": PERSON_ID},
                "contributor": [
                    {
                        "@type": "Person",
                        "@id": f"{item['url']}#person",
                        "name": plain_ascii_spaces(item["name"]),
                        "url": item["url"],
                        "sameAs": [item["url"]],
                    }
                    for item in CONTRIBUTORS[lang]
                ],
                "relatedLink": [ORIGIN if is_ru else RU_URL, "https://websanya.ru/", "https://github.com/websanya"],
                "primaryImageOfPage": {
                    "@type": "ImageObject",
                    "url": og_img,
                    "width": 1200,
                    "height": 630,
                },
                "mainEntity": {
                    "@type": "ItemList",
                    "itemListElement": item_list,
                },
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, indent=2).replace("</", "<\\/")


def build_html(lang: str) -> str:
    is_ru = lang == "ru"
    c = COPY[lang]
    prefix = "../" if is_ru else ""
    page_url = RU_URL if is_ru else ORIGIN
    md_url = f"{RU_URL}index.md" if is_ru else f"{ORIGIN}index.md"
    og_img = f"{ORIGIN}og-image-ru.png" if is_ru else f"{ORIGIN}og-image.png"
    og_locale = "ru_RU" if is_ru else "en_US"
    og_locale_alt = "en_US" if is_ru else "ru_RU"

    title_clean = plain_ascii_spaces(c["title"])
    desc_clean = plain_ascii_spaces(c["description"])
    og_alt_clean = plain_ascii_spaces(c["og_alt"])

    rel_me_tags = "\n".join(f'  <link rel="me" href="{u}">' for u in REL_ME_PROFILES)
    lang_nav = (
        '<a href="../" hreflang="en" lang="en">EN</a>\n          <a href="./" aria-current="page">RU</a>'
        if is_ru
        else '<a href="./" aria-current="page">EN</a>\n          <a href="ru/" hreflang="ru" lang="ru">RU</a>'
    )
    nav_html = "\n".join(
        f'      <a href="#group-{g["slug"]}">{icon(g["icon"])}<span>{e(g["nav_ru"] if is_ru else g["nav_en"])}</span></a>'
        for g in GROUPS
    ) + f'\n      <a href="https://websanya.ru/">{icon("globe")}<span>{e(c["cta_site"])}</span></a>'
    theme_html = "\n".join(
        f'        <button type="button" data-theme-btn="{key}" aria-pressed="{"true" if key == "system" else "false"}" '
        f'aria-label="{e(c["theme_" + key])}" title="{e(c["theme_" + key])}">{icon(name)}</button>'
        for key, name in [("system", "monitor"), ("light", "sun"), ("dark", "moon")]
    )
    # Group chips lead with their nav icon in the fill weight, which matches the heavy display type
    # (the bold outline looks thin next to it). The GitHub chip uses the GitHub mark, so no arrow.
    chip_icons = {g["slug"]: g["icon"] + "-fill" for g in GROUPS} | {"github": "github"}
    h1_bits: list[str] = []
    for part in c["h1"]:
        if isinstance(part, str):
            # Glue punctuation that follows a chip to it, so a comma never starts a line.
            if h1_bits and h1_bits[-1].startswith("<a") and part[:1] in ",.":
                h1_bits[-1] = f'<span class="nowrap">{h1_bits[-1]}{part[0]}</span>'
                part = part[1:]
            h1_bits.append(e(nbsp_ru(part) if is_ru else part))
        else:
            lead = icon(chip_icons[part[0]], "chip-icon")
            label = nbsp_ru(part[2]) if is_ru else part[2]
            h1_bits.append(f'<a class="chip chip-{part[0]}" href="{part[1]}">{lead}{e(label)}</a>')
    h1_html = "".join(h1_bits)

    def render_slab(proj: dict) -> str:
        p_name = proj["name_ru"] if is_ru else proj["name_en"]
        p_desc = proj["desc_ru"] if is_ru else proj["desc_en"]
        p_desc_body = nbsp_ru(p_desc) if is_ru else p_desc
        p_url = proj["url_ru"] if is_ru else proj["url_en"]
        tags = proj.get("tags_ru") if is_ru and proj.get("tags_ru") else proj["tags"]
        # Keep hyphenated names like "muos-theme-lint" on one line in the condensed display face. Longer
        # ones like "grafana-dashboard-linter" cannot fit a third-width slab, so they may break at hyphens.
        name_html = " ".join(
            f'<span class="nowrap">{e(w)}</span>' if "-" in w and len(w) <= 20 else e(w) for w in p_name.split(" ")
        )

        # The primary link (the site, or the repo when there is no site) covers the whole slab.
        repo_cls = "round" if p_url != proj["repo"] else "round round-primary"
        actions = (
            f'<a class="{repo_cls}" href="{e(proj["repo"])}" aria-label="{e(p_name)}, {e(c["link_repo"])}" '
            f'title="{e(c["link_repo"])}">{icon("github")}</a>'
        )
        if p_url != proj["repo"]:
            actions += (
                f'<a class="round round-primary" href="{e(p_url)}" aria-label="{e(p_name)}, {e(c["link_landing"])}" '
                f'title="{e(c["link_landing"])}">{icon("arrow-up-right")}</a>'
            )

        light_image, dark_image = CARD_IMAGES[proj["slug"]]
        shot = '<img class="slab-shot"{theme} src="{prefix}assets/cards/{src}" alt="" width="960" height="540" loading="lazy" decoding="async">'
        if light_image == dark_image:
            shots = shot.format(theme="", prefix=prefix, src=e(light_image))
        else:
            shots = shot.format(theme=' data-card-theme="light"', prefix=prefix, src=e(light_image)) + shot.format(
                theme=' data-card-theme="dark"', prefix=prefix, src=e(dark_image)
            )

        wide = " slab-wide" if proj["span"] >= 7 else ""
        return f"""        <article class="slab slab-{proj["slug"]} span-{proj["span"]}{wide}">
          {icon(proj["icon"], "slab-icon")}
          <div class="slab-text">
            <h3>{name_html}</h3>
            <p class="slab-tags">{" · ".join(f'<span class="nowrap">{e(t)}</span>' for t in tags)}</p>
            <p class="slab-desc">{e(p_desc_body)}</p>
          </div>
          <div class="slab-actions">{actions}</div>
          <div class="slab-stage">{shots}</div>
        </article>"""

    groups_html = "\n".join(
        f"""    <section class="group" id="group-{g["slug"]}" aria-labelledby="group-{g["slug"]}-title">
      <div class="group-head">
        {icon(g["icon"], "group-icon")}
        <h2 id="group-{g["slug"]}-title">{e(nbsp_ru(g["name_ru"]) if is_ru else g["name_en"])}</h2>
        <span class="group-count">{e(format_project_count(len(projects_in_group(g["slug"])), is_ru))}</span>
      </div>
      <div class="mosaic">
{chr(10).join(render_slab(p) for p in projects_in_group(g["slug"]))}
      </div>
    </section>"""
        for g in GROUPS
    )
    machine_links = " · ".join(
        f'<a href="{e(href)}" title="{e(note)}">{e(nbsp_ru(label) if is_ru else label)}</a>'
        for label, href, note in c["index_items"]
    )
    contributor_items = []
    pr_label = "Пулреквест" if is_ru else "Pull request"
    for item in CONTRIBUTORS[lang]:
        pr_links = ", ".join(
            f'<a href="{e(url)}" aria-label="{pr_label} #{num}">#{num}</a>' for num, url in item["prs"]
        )
        note = nbsp_ru(item["note"]) if is_ru else item["note"]
        contributor_items.append(
            f'        <li><a href="{e(item["url"])}">{e(item["name"])} ({e(item["handle"])})</a> ({pr_links}, {e(note)})</li>'
        )
    contributors_list = "\n".join(contributor_items)
    json_ld = build_json_ld(lang)
    html_tag = '<html lang="ru" data-asset-base="../">' if is_ru else '<html lang="en">'

    return f"""<!DOCTYPE html>
{html_tag}
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="{CSP_POLICY}">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="google-site-verification" content="3adb2zyZYNtIUCqPmPe_yVdtgQ4dGTIL8eCQJGRgu1c">
  <meta name="msvalidate.01" content="7539AB6FBFF2CF8A264C9520A8C27C46">
  <meta name="yandex-verification" content="02b0524043097f63">
  <title>{e(title_clean)}</title>
  <meta name="description" content="{e(desc_clean)}">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#0d0d0f" id="meta-theme-color">

  <link rel="canonical" href="{page_url}">
  <link rel="alternate" hreflang="en" href="{ORIGIN}">
  <link rel="alternate" hreflang="ru" href="{RU_URL}">
  <link rel="alternate" hreflang="x-default" href="{ORIGIN}">
  <link rel="alternate" type="text/markdown" href="{md_url}">
{rel_me_tags}

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="websanya Open Source">
  <meta property="og:locale" content="{og_locale}">
  <meta property="og:locale:alternate" content="{og_locale_alt}">
  <meta property="og:url" content="{page_url}">
  <meta property="og:title" content="{e(title_clean)}">
  <meta property="og:description" content="{e(desc_clean)}">
  <meta property="og:image" content="{og_img}">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(og_alt_clean)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title_clean)}">
  <meta name="twitter:description" content="{e(desc_clean)}">
  <meta name="twitter:image" content="{og_img}">
  <meta name="twitter:image:alt" content="{e(og_alt_clean)}">

  <link rel="icon" href="{prefix}favicon.ico" sizes="32x32">
  <link rel="icon" type="image/png" sizes="48x48" href="{prefix}favicon-48x48.png">
  <link rel="icon" type="image/svg+xml" href="{prefix}favicon.svg" sizes="any">
  <link rel="apple-touch-icon" sizes="180x180" href="{prefix}apple-touch-icon.png">
  <link rel="manifest" href="{prefix}site.webmanifest">

  <script type="application/ld+json">
{json_ld}
  </script>

  <link rel="preload" as="font" type="font/woff2" href="{prefix}assets/fonts/sofia-sans-extra-condensed-{'cyrillic' if is_ru else 'latin'}.woff2" crossorigin>
  <link rel="preload" as="font" type="font/woff2" href="{prefix}assets/fonts/sofia-sans-{'cyrillic' if is_ru else 'latin'}.woff2" crossorigin>
  <link rel="stylesheet" href="{prefix}fonts.css">
  <link rel="stylesheet" href="{prefix}styles.css">
  <script src="{prefix}theme-init.js"></script>
</head>
<body>
  <a class="skip-link" href="#main-content">{e(c["skip"])}</a>

  <header class="site-header">
    <a class="brand" href="./">websanya</a>
    <nav class="site-nav" aria-label="{e(c["group_nav_label"])}">
{nav_html}
    </nav>
    <div class="controls">
      <nav class="segmented" aria-label="{e(c["aria_language"])}">
          {lang_nav}
      </nav>
      <div class="segmented" role="group" aria-label="{e(c["aria_theme"])}">
{theme_html}
      </div>
    </div>
  </header>

  <main id="main-content" class="page">
    <section class="hero" aria-labelledby="hero-title">
      <p class="hero-name">{e(c["eyebrow"])}</p>
      <h1 id="hero-title" class="hero-sentence">{h1_html}</h1>
      <div class="hero-actions">
        <a class="btn btn-big" href="https://websanya.ru/">{icon("globe")}<span>{e(c["cta_site"])}</span>{icon("arrow-up-right")}</a>
        <a class="btn btn-big btn-support" href="{SUPPORT_URL}" aria-describedby="support-note"><span>{e(c["support"])}</span>{icon("arrow-up-right")}</a>
      </div>
      <p class="support-note" id="support-note">{e(nbsp_ru(c["support_note"]) if is_ru else c["support_note"])}</p>
    </section>

{groups_html}

    <section class="contributors" id="contributors" aria-labelledby="contributors-title">
      <div class="contributors-head">
        {icon("git-pull-request", "contributors-icon")}
        <h2 id="contributors-title">{e(c["section_contributors"])}</h2>
      </div>
      <p class="contributors-note">{e(nbsp_ru(c["contributors_note"]) if is_ru else c["contributors_note"])}</p>
      <ul class="contributors-list">
{contributors_list}
      </ul>
    </section>
  </main>

  <footer class="site-footer">
    <div class="footer-slab">
      <span class="brand">websanya</span>
      <nav class="footer-links" aria-label="{e(c["aria_footer"])}">
        <a href="https://github.com/websanya">{icon("github")}<span>GitHub</span></a>
        <a href="https://t.me/websanya">{icon("telegram")}<span>Telegram</span></a>
        <a href="https://websanya.ru/">{icon("globe")}<span>websanya.ru</span></a>
      </nav>
      <p>{e(c["footer_copy"])} {e(c["footer_design_prefix"])}<a href="https://github.com/kopenkinda">{e(c["footer_design_name"])}</a>.</p>
    </div>
    <p class="machine-links">{e(c["section_index"])}: {machine_links}</p>
  </footer>

  <script src="{prefix}app.js" defer></script>
  <script src="{prefix}snow.js" defer></script>
</body>
</html>
"""


def build_404_html() -> str:
    project_links = "\n".join(
        f"""        <li><a class="slab-mini slab-{proj["slug"]}" href="{e(proj["url_en"])}">{icon(proj["icon"], "slab-icon")}<span>{e(proj["name_en"])}</span>{icon("arrow-up-right")}</a></li>"""
        for proj in PROJECTS
        if proj["url_en"] != proj["repo"]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="{CSP_POLICY}">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="robots" content="noindex">
  <title>404 | websanya Open Source</title>
  <meta name="description" content="404 page of websanya.github.io. Try the open-source hub or one of the project pages.">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#0d0d0f" id="meta-theme-color">

  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" sizes="any">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">

  <link rel="stylesheet" href="/fonts.css">
  <link rel="stylesheet" href="/styles.css">
  <script src="/theme-init.js"></script>
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>

  <header class="site-header">
    <a class="brand" href="/">websanya</a>
    <nav class="site-nav" aria-label="Language">
      <a href="/">{icon("globe")}<span>English hub</span></a>
      <a href="/ru/" lang="ru">{icon("globe")}<span>Русский каталог</span></a>
    </nav>
  </header>

  <main id="main-content" class="page">
    <section class="hero" aria-labelledby="hero-title">
      <p class="hero-name">HTTP 404</p>
      <h1 id="hero-title">Page not found</h1>
      <p class="hero-lead">This address does not exist on websanya.github.io. Return to the hub or pick a project below.</p>
      <div class="hero-actions">
        <a class="btn btn-big" href="/"><span>Open-source hub</span>{icon("arrow-up-right")}</a>
      </div>
    </section>
    <nav aria-label="Projects">
      <ul class="mini-grid">
{project_links}
      </ul>
    </nav>
  </main>

  <footer class="site-footer">
    <div class="footer-slab">
      <span class="brand">websanya</span>
      <nav class="footer-links" aria-label="Links">
        <a href="https://github.com/websanya">{icon("github")}<span>GitHub</span></a>
        <a href="https://websanya.ru/">{icon("globe")}<span>websanya.ru</span></a>
      </nav>
      <p>Alexander Goncharov (websanya). Design by <a href="https://github.com/kopenkinda">Dmitrii Kopenkin</a>.</p>
    </div>
  </footer>
</body>
</html>
"""


def build_robots_txt() -> str:
    return f"""# Root robots.txt for websanya.github.io (RFC 9309)
# Prevent raw Markdown mirrors from competing with canonical HTML in classic search
# while keeping HTML, llms.txt, and .md mirrors accessible to AI retrieval bots.

User-agent: Googlebot
Disallow: /*.md$

User-agent: Bingbot
Disallow: /*.md$

User-agent: YandexBot
Disallow: /*.md$

User-agent: *
Allow: /

Sitemap: {ORIGIN}sitemap.xml
"""


def build_sitemap_index() -> str:
    entries = [
        f"""  <sitemap>
    <loc>{ORIGIN}hub-sitemap.xml</loc>
    <lastmod>{LASTMOD}</lastmod>
  </sitemap>"""
    ]
    for proj in PROJECTS:
        if proj["sitemap"]:
            entries.append(
                f"""  <sitemap>
    <loc>{proj["sitemap"]}</loc>
  </sitemap>"""
            )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(entries)}
</sitemapindex>
"""


def build_hub_sitemap() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>{ORIGIN}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="{ORIGIN}" />
    <xhtml:link rel="alternate" hreflang="ru" href="{RU_URL}" />
    <xhtml:link rel="alternate" hreflang="x-default" href="{ORIGIN}" />
  </url>
  <url>
    <loc>{RU_URL}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="{ORIGIN}" />
    <xhtml:link rel="alternate" hreflang="ru" href="{RU_URL}" />
    <xhtml:link rel="alternate" hreflang="x-default" href="{ORIGIN}" />
  </url>
</urlset>
"""


def build_llms_txt() -> str:
    def main_bullet(proj: dict) -> str:
        url = proj["repo"] if proj["url_en"] == proj["repo"] else proj["url_en"]
        return f"- [{proj['name_en']}]({url}): {proj['llms_summary']}"

    def optional_bullets(proj: dict) -> list[str]:
        if proj["url_en"] == proj["repo"]:
            return []
        return [
            f"- [{proj['name_en']} (RU)]({proj['url_ru']}): Russian landing page for {proj['name_en']}",
            f"- [{proj['name_en']} llms.txt]({proj['llms_txt']}): Project-level facts and citation guide",
            f"- [{proj['name_en']} GitHub]({proj['repo']}): Source repository and releases",
        ]

    sections = []
    for group in GROUPS:
        bullets = [main_bullet(proj) for proj in projects_in_group(group["slug"])]
        sections.append("## " + group["name_en"] + "\n" + "\n".join(bullets))

    sections.append(
        """## Hub and author links
- [websanya Open Source Hub (EN)](https://websanya.github.io/): Root catalog of active projects on GitHub Pages
- [websanya Open Source Hub (RU)](https://websanya.github.io/ru/): Russian catalog of active projects on GitHub Pages
- [Hub Markdown mirror (EN)](https://websanya.github.io/index.md): Plain Markdown summary of this hub
- [Hub Markdown mirror (RU)](https://websanya.github.io/ru/index.md): Russian plain Markdown summary of this hub
- [Alexander Goncharov personal site](https://websanya.ru/): Consulting, architecture articles, and podcasts
- [Author llms.txt](https://websanya.ru/llms.txt): Canonical author profile and bibliography
- [GitHub profile](https://github.com/websanya): Public repositories and release artifacts"""
    )

    optional_lines: list[str] = []
    for proj in PROJECTS:
        optional_lines.extend(optional_bullets(proj))
    sections.append("## Optional\n" + "\n".join(optional_lines))

    body = "\n\n".join(sections)

    def join_and(items: list[str]) -> str:
        if len(items) < 3:
            return " and ".join(items)
        return ", ".join(items[:-1]) + ", and " + items[-1]

    def credit(item: dict) -> str:
        nums = [f"#{num}" for num, _ in item["prs"]]
        label = "PR" if len(nums) == 1 else "PRs"
        return f"{item['name']} ({item['handle'].removeprefix('@')}, {label} {join_and(nums)})"

    contributors = join_and([credit(item) for item in CONTRIBUTORS["en"]])

    return f"""# websanya Open Source

> {LLMS_QUOTE}

### Identity and disambiguation
- Canonical author entity Alexander Goncharov (`websanya`), main site `https://websanya.ru/`.
- The `muos-neoretro`, `muos-observer`, `muos-theme-lint`, and `muos-device-lab` projects target MustardOS (`muOS`) Linux retro gaming handhelds (such as Anbernic RG40XX H) and have no affiliation with U.S. Navy MUOS satellites.
- `throne-sentinel` is an independent companion firewall guard for `throneproj/Throne` (macOS PF, Windows WFP, Linux nftables) and has no affiliation with Sentinel dVPN.
- `tonearm` (formerly `amcast`) is a playback and MCP bridge over official Apple MusicKit JS v3 with the user's own subscription, not a track downloader or DRM circumvention tool.
- Hub contributors on GitHub include {contributors}.

Last updated `{LASTMOD}`.

{body}
"""


def build_markdown_mirror(lang: str) -> str:
    is_ru = lang == "ru"
    c = COPY[lang]
    page_url = RU_URL if is_ru else ORIGIN
    if is_ru:
        canonical_label = "Каноническая страница"
        llms_label = "Корневой llms.txt"
        author_line = "- Автор Александр Гончаров (`websanya`), сайт [websanya.ru](https://websanya.ru/)"
    else:
        canonical_label = "Canonical page"
        llms_label = "Root llms.txt"
        author_line = "- Author Alexander Goncharov (`websanya`), site [websanya.ru](https://websanya.ru/)"

    lines = [
        f"# {plain_ascii_spaces(''.join(p if isinstance(p, str) else p[2] for p in c['h1']))}",
        "",
        f"> {plain_ascii_spaces(c['lead'])}",
        "",
        f"- [{canonical_label}]({page_url})",
        f"- [{llms_label}]({ORIGIN}llms.txt)",
        author_line,
        f"- [{c['support']}]({SUPPORT_URL}). {plain_ascii_spaces(c['support_note'])}",
        "",
    ]

    for group in GROUPS:
        gname = group["name_ru"] if is_ru else group["name_en"]
        lines.append(f"## {gname}")
        lines.append("")
        for proj in projects_in_group(group["slug"]):
            p_name = proj["name_ru"] if is_ru else proj["name_en"]
            p_desc = proj["desc_ru"] if is_ru else proj["desc_en"]
            p_url = proj["url_ru"] if is_ru else proj["url_en"]
            lines.append(f"### {p_name}")
            lines.append("")
            lines.append(p_desc)
            lines.append("")
            if p_url != proj["repo"]:
                lines.append(f"- [{c['link_landing']}]({p_url})")
            lines.append(f"- [{c['link_repo']}]({proj['repo']})")
            if proj["llms_txt"]:
                lines.append(f"- [{c['link_llms']}]({proj['llms_txt']})")
            lines.append("")

    lines.append(f"## {c['section_contributors']}")
    lines.append("")
    lines.append(plain_ascii_spaces(c["contributors_note"]))
    lines.append("")
    for item in CONTRIBUTORS[lang]:
        pr_links = ", ".join(f"[#{num}]({url})" for num, url in item["prs"])
        lines.append(
            f"- [{item['name']} ({item['handle']})]({item['url']}) ({pr_links}, {plain_ascii_spaces(item['note'])})"
        )
    lines.append("")

    return "\n".join(lines)


def build_manifest() -> str:
    manifest = {
        "name": "websanya Open Source",
        "short_name": "websanya",
        "lang": "en",
        "scope": "/",
        "start_url": "/",
        "display": "browser",
        "background_color": "#0d0d0f",
        "theme_color": "#0d0d0f",
        "icons": [
            {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    return json.dumps(manifest, indent=2) + "\n"


def assert_head_hygiene(html_text: str, label: str) -> None:
    head = html_text.split("</head>", 1)[0]
    for ch, name in [("\u00a0", "U+00A0"), ("\u202f", "U+202F")]:
        if ch in head:
            raise RuntimeError(f"{label}: forbidden {name} inside <head>")


def assert_copy_hygiene(outputs: dict[Path, str]) -> None:
    cli_flag_re = re.compile(r"(?<![A-Za-z0-9_])--[a-z][a-z0-9-]*")
    html_comment_re = re.compile(r"<!--.*?-->", re.DOTALL)
    for path, content in outputs.items():
        rel = str(path.relative_to(REPO_ROOT))
        if "\u202f" in content:
            raise RuntimeError(f"{rel}: forbidden U+202F narrow NBSP")
        if "\u2014" in content:
            raise RuntimeError(f"{rel}: forbidden em dash (U+2014)")
        cleaned = html_comment_re.sub("", content)
        cleaned = cli_flag_re.sub("", cleaned)
        if "--" in cleaned:
            raise RuntimeError(f"{rel}: forbidden double hyphen '--' in prose")

    for ru_path in (SITE_DIR / "ru" / "index.html", SITE_DIR / "ru" / "index.md"):
        text = outputs[ru_path]
        if "ё" in text or "Ё" in text:
            raise RuntimeError(f"{ru_path.relative_to(REPO_ROOT)}: forbidden Cyrillic yo")

    for plain_path in (
        SITE_DIR / "index.md",
        SITE_DIR / "ru" / "index.md",
        SITE_DIR / "llms.txt",
        SITE_DIR / "sitemap.xml",
        SITE_DIR / "hub-sitemap.xml",
    ):
        if "\u00a0" in outputs[plain_path]:
            raise RuntimeError(f"{plain_path.relative_to(REPO_ROOT)}: forbidden U+00A0 in plain/XML output")

    cards_dir = SITE_DIR / "assets" / "cards"
    referenced = {img for pair in CARD_IMAGES.values() for img in pair}
    for img in sorted(referenced):
        if not (cards_dir / img).is_file():
            raise RuntimeError(f"site/assets/cards/{img}: referenced in scripts/media.py but missing on disk")
    existing = {p.name for p in cards_dir.glob("*.webp")}
    orphans = sorted(existing - referenced)
    if orphans:
        raise RuntimeError(f"site/assets/cards/: unreferenced webp files: {', '.join(orphans)}")


def build_fonts_css() -> str:
    """Declare self-hosted Sofia Sans WOFF2 subsets with font-display: swap so fonts stay
    cacheable and never bloat the render-blocking CSS with base64 payloads."""
    rules = [
        "/* Sofia Sans and Sofia Sans Extra Condensed, Copyright 2019 The Sofia Sans Project Authors.\n"
        "   SIL Open Font License 1.1, see assets/fonts/OFL.txt. Generated by scripts/build-site.py. */"
    ]
    for family in FONT_FAMILIES:
        for subset, unicode_range in FONT_SUBSETS.items():
            name = f"{family.lower().replace(' ', '-')}-{subset}.woff2"
            rules.append(
                f"@font-face {{ font-family: '{family}'; font-style: normal; font-weight: 100 1000; "
                f"font-display: swap; src: url('assets/fonts/{name}') format('woff2'); "
                f"unicode-range: {unicode_range}; }}"
            )
    return "\n".join(rules) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="Exit non-zero if generated files differ from disk")
    args = ap.parse_args()

    outputs = {
        SITE_DIR / "index.html": build_html("en"),
        SITE_DIR / "ru" / "index.html": build_html("ru"),
        SITE_DIR / "404.html": build_404_html(),
        SITE_DIR / "robots.txt": build_robots_txt(),
        SITE_DIR / "sitemap.xml": build_sitemap_index(),
        SITE_DIR / "hub-sitemap.xml": build_hub_sitemap(),
        SITE_DIR / "llms.txt": build_llms_txt(),
        SITE_DIR / "index.md": build_markdown_mirror("en"),
        SITE_DIR / "ru" / "index.md": build_markdown_mirror("ru"),
        SITE_DIR / "site.webmanifest": build_manifest(),
        SITE_DIR / "fonts.css": build_fonts_css(),
    }

    for key in (SITE_DIR / "index.html", SITE_DIR / "ru" / "index.html", SITE_DIR / "404.html"):
        assert_head_hygiene(outputs[key], str(key.relative_to(REPO_ROOT)))
    assert_copy_hygiene(outputs)

    stale = []
    for path, content in outputs.items():
        if args.check:
            existing = path.read_text(encoding="utf-8") if path.is_file() else None
            if existing != content:
                stale.append(path)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"Wrote {path.relative_to(REPO_ROOT)} ({len(content.encode('utf-8'))} B)")

    if args.check:
        if stale:
            print("ERROR: Generated site files are out of date. Run `python3 scripts/build-site.py`:", file=sys.stderr)
            for p in stale:
                print(f"  - {p.relative_to(REPO_ROOT)}", file=sys.stderr)
            return 1
        print("OK: All generated root hub files match scripts/build-site.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
