# Делаю инструменты для консолей на muOS, macOS и серверов и ИИ-агентов и ботов. Все исходники на GitHub.

> Здесь собраны мои проекты для портативных консолей, домашних серверов и повседневной работы. У каждого проекта есть ссылка на исходный код и инструкция по запуску.

- [Каноническая страница](https://websanya.github.io/ru/)
- [Корневой llms.txt](https://websanya.github.io/llms.txt)
- Автор Александр Гончаров (`websanya`), сайт [websanya.ru](https://websanya.ru/)
- [Поддержать на Boosty](https://boosty.to/websanya). С вашей помощью я покупаю устройства для тестов и оплачиваю API для ботов.

## Консоли на muOS

### NeoRetro для muOS

Пара темной и светлой тем для muOS (MustardOS) 2601 Jacaranda, 2606 Andromeda и 2612 Supernova. Отдельная нативная верстка под пять разрешений экрана (от 640x480 до 1280x720), горизонтальная карусель Explore, палитры заставок Theme Lab на 2612 и архивы Companion под конкретную прошивку, которые ставятся без SSH. Непрозрачные игровые HUD-оверлеи есть для 2601 и 2606 (на 2612 их убрали).

- [Сайт и описание](https://websanya.github.io/muos-neoretro/ru/)
- [Репозиторий GitHub](https://github.com/websanya/muos-neoretro)
- [llms.txt](https://websanya.github.io/muos-neoretro/llms.txt)

### muos-observer

Серверный трекер игрового времени и батареи для консолей на muOS 2606 Andromeda и 2612 Supernova (Go и SQLite). Добавляет анализ сна Battery Lab по wake.trace (сон ядра S3), карточки 1080x1350, RetroAchievements, автообнаружение Home Assistant MQTT и метрики в Prometheus, Grafana, Zabbix и Loki без записи телеметрии на microSD.

- [Сайт и описание](https://websanya.github.io/muos-observer/ru/)
- [Репозиторий GitHub](https://github.com/websanya/muos-observer)
- [llms.txt](https://websanya.github.io/muos-observer/llms.txt)

### muos-theme-lint

Проверяет конфиги тем muOS 2606 и 2612 Supernova на порядок загрузки INI/JSON-схем, файлы заставок Theme Lab и совместимость глифов PlutoSVG. Работает как Python CLI и GitHub Action без зависимостей.

- [Репозиторий GitHub](https://github.com/websanya/muos-theme-lint)

### muos-device-lab

Стенд на Python 3.12+ без сторонних пакетов для удаленных E2E-тестов консолей muOS по SSH. Отправляет нажатия через evemu-event и снимает экран через screen.sh (проверен на Anbernic RG40XX H под muOS 2606 и 2612; громкость audiocodec и read-only снимки USB-контроллеров проверены на 2612).

- [Репозиторий GitHub](https://github.com/websanya/muos-device-lab)

## macOS и системные утилиты

### throne-sentinel

Страж файрвола для Throne headless на macOS (PF), Windows (WFP) и Linux (nftables). Блокирует внешний трафик при падении туннеля (fail-closed). В комплекте иконка в трее, локальная панель Battle-Card, CLI и апдейтер с проверкой SHA-256 на Rust без Electron.

- [Сайт и описание](https://websanya.github.io/throne-sentinel/ru/)
- [Репозиторий GitHub](https://github.com/websanya/throne-sentinel)
- [llms.txt](https://websanya.github.io/throne-sentinel/llms.txt)

### homebrew-tap

Мой Homebrew-tap для утилит под macOS. Сейчас через него ставится throne-sentinel (brew install websanya/tap/throne-sentinel).

- [Репозиторий GitHub](https://github.com/websanya/homebrew-tap)

### scoop-bucket

Мой Scoop-bucket для утилит под Windows. Сейчас через него ставится throne-sentinel (scoop install websanya/throne-sentinel).

- [Репозиторий GitHub](https://github.com/websanya/scoop-bucket)

### backup-proof

CLI-утилита на Python 3.12+ без внешних зависимостей. Проверяет свежесть снимков Restic, ищет обязательные файлы внутри последнего бэкапа и ловит расхождения локальных конфигов. Пишет JSON, метрики Prometheus textfile и пинги Healthchecks без редиректов.

- [Сайт и описание](https://websanya.github.io/backup-proof/ru/)
- [Репозиторий GitHub](https://github.com/websanya/backup-proof)
- [llms.txt](https://websanya.github.io/backup-proof/llms.txt)

### fleet-vpn-telemetry

Собирает поклиентскую телеметрию WireGuard, AmneziaWG, Xray/VLESS и TrustTunnel на Python 3.12+ без сторонних пакетов. Разделяет прямые и транзитные маршруты, выгружает JSON, Zabbix LLD и метрики Prometheus textfile.

- [Сайт и описание](https://websanya.github.io/fleet-vpn-telemetry/ru/)
- [Репозиторий GitHub](https://github.com/websanya/fleet-vpn-telemetry)
- [llms.txt](https://websanya.github.io/fleet-vpn-telemetry/llms.txt)

### grafana-dashboard-linter

Статический линтер JSON-дашбордов Grafana на Python 3.12+ без зависимостей (CLI, GitHub Action и pre-commit хук). Ловит битые ссылки /d/<uid>, наложения gridPos, ошибки датасорсов, проблемы контраста Light/Dark и мобильные правила 390px с отчетом в SARIF 2.1.0.

- [Сайт и описание](https://websanya.github.io/grafana-dashboard-linter/ru/)
- [Репозиторий GitHub](https://github.com/websanya/grafana-dashboard-linter)
- [llms.txt](https://websanya.github.io/grafana-dashboard-linter/llms.txt)

### zen-toolkit

Модульный плагин WordPress с 20 переключаемыми модулями для безопасности, скорости, разметки и текстов. Добавляет хеши X-Zen-CSP для nginx, Markdown и llms.txt, аналитику с DNT/GPC, отдачу WebP и обновления из GitHub Releases с проверкой SHA-256.

- [Сайт и описание](https://websanya.github.io/zen-toolkit/ru/)
- [Репозиторий GitHub](https://github.com/websanya/zen-toolkit)
- [llms.txt](https://websanya.github.io/zen-toolkit/llms.txt)

### PR Horizon

Self-hosted дашборд PR и issues для GitHub на Rust, Nuxt 4 и SQLite. Общий Inbox объединяет очереди Maintainer, My PRs и My Issues, показывает время ожидания и шаги Actions (без имен раннеров), строит граф зависимостей стеков PR, считает время до мержа и читает метаданные PR Artifacts без тел. Включает светлую и темную темы Horizon на Legato UI 1.7.

- [Репозиторий GitHub](https://github.com/websanya/pr-horizon)

## ИИ-агенты и боты

### drawio-diagrams

Навык для ИИ-агентов, который создает редактируемые схемы в draw.io. Проверяет пересечения линий, наложения блоков и контраст. Поддерживает C4, UML и построение ER-диаграмм по SQL DDL.

- [Сайт и описание](https://websanya.github.io/drawio-diagrams/ru/)
- [Репозиторий GitHub](https://github.com/websanya/drawio-diagrams)
- [llms.txt](https://websanya.github.io/drawio-diagrams/llms.txt)

### slovobot-pro

Telegram-бот для групповых чатов делает стикеры с цитатами, ведет репутацию, устраивает игры дня, присылает вечерние сводки и выдает 20 достижений. В Mini App, который включает владелец бота, есть статистика, квиз по цитатам, витрина достижений и настройки администратора.

- [Сайт и описание](https://websanya.github.io/slovobot-pro/ru/)
- [Репозиторий GitHub](https://github.com/websanya/slovobot-pro)
- [llms.txt](https://websanya.github.io/slovobot-pro/llms.txt)

### Ironscribe

Telegram-бот для асинхронных партий в D&D 5e. ИИ-мастер описывает сцены, а движок на Rust бросает кубики, применяет правила и следит за очередностью ходов.

- [Сайт и описание](https://websanya.github.io/ironscribe/ru/)
- [Репозиторий GitHub](https://github.com/websanya/ironscribe)
- [llms.txt](https://websanya.github.io/ironscribe/llms.txt)

### station-suite

Набор Rust-сервисов для кастомных Яндекс Станций Миди и Лайт 2. Включает демон железа с защищенным RGB-кольцом и рассветом (panel_ring=guarded-v1) и 7-сегментными часами погоды и европейского AQI, а также MCP-сервер на 12 инструментов (10 в профиле Child) с M3U8-релеем радио, RSS-дайджестами, прогнозами Open-Meteo и опциональным двусторонним Telegram-пейджером. Работает в паре с веб-панелью station-panel.

- [Сайт и описание](https://websanya.github.io/station-suite/ru/)
- [Репозиторий GitHub](https://github.com/websanya/station-suite)
- [llms.txt](https://websanya.github.io/station-suite/llms.txt)

### station-panel

Веб-панель на Vue 3 и Legato UI для рутованных Яндекс Станций с темами Ceramic и Dusk. Включает очередь сообщений для каждой колонки, маршрутизацию голоса, защищенное RGB-кольцо и часы (проверены на Миди и Лайт 2), журналы, проверку музыки, каталог из 15 моделей и строгий CSP.

- [Сайт и описание](https://websanya.github.io/station-panel/ru/)
- [Репозиторий GitHub](https://github.com/websanya/station-panel)
- [llms.txt](https://websanya.github.io/station-panel/llms.txt)

### tonearm

Демон Apple Music на Rust, который крутит официальный MusicKit JS v3 в безголовом Chrome через CDP. Раздает Icecast-совместимый /live.mp3 и нативный HTTP FLAC /live.flac (sink PCM без второго lossy-кодирования), REST/SSE API, /mcp и вебхук /v1/voice.

- [Сайт и описание](https://websanya.github.io/tonearm/ru/)
- [Репозиторий GitHub](https://github.com/websanya/tonearm)
- [llms.txt](https://websanya.github.io/tonearm/llms.txt)

### tg-mtproto-rss

Read-only мост из Telegram MTProto в RSS 2.0 на Rust и библиотеке grammers. Отдает ленты публичных и приватных каналов по локальному HTTP, шифрует файл сессии на диске, кэширует посты с TTL на канал и экспортирует метрики Prometheus.

- [Сайт и описание](https://websanya.github.io/tg-mtproto-rss/ru/)
- [Репозиторий GitHub](https://github.com/websanya/tg-mtproto-rss)
- [llms.txt](https://websanya.github.io/tg-mtproto-rss/llms.txt)

### tg-raw

Rust-крейт без unsafe, который добавляет свежие методы Telegram Bot API 9.2-10.5 поверх teloxide 0.17 через общий клиент reqwest. Поддерживает цветные и неактивные кнопки, исчезающие сообщения, стриминг черновиков sendMessageDraft и теги участников чата.

- [Репозиторий GitHub](https://github.com/websanya/tg-raw)

## Участники

Разработчики, чьи пулреквесты вошли в код этого каталога.

- [Дмитрий Копенкин (@kopenkinda)](https://github.com/kopenkinda) ([#1](https://github.com/websanya/websanya.github.io/pull/1), [#2](https://github.com/websanya/websanya.github.io/pull/2), плиточная сетка каталога и карточки)
- [Эдем Бейтуллаев (@EdemBey)](https://github.com/EdemBey) ([#9](https://github.com/websanya/websanya.github.io/pull/9), [#10](https://github.com/websanya/websanya.github.io/pull/10), компактная мобильная шапка и зимний снег на карточках)
