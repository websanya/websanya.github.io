# websanya.github.io

Статический каталог открытых проектов. Английская страница лежит в `site/index.html`, русская в `site/ru/index.html`. Страницы, JSON-LD, `llms.txt`, карты сайта и Markdown-зеркала собирает `scripts/build-site.py`, а карточки Open Graph строит `scripts/build-og.py`.

Каждый проект показан цветной плашкой с иконкой и скриншотом. Картинки подстраиваются под выбранную тему (кроме общих превью, где тема уже показана сразу или выбран один кадр). Без JavaScript страница открывается в темной теме.

Иконки лежат в `scripts/icons` (Phosphor в начертании bold, знаки GitHub и Telegram из Simple Icons). Цвет плашки задает класс `.slab-<slug>` в `site/styles.css`.

Соответствие изображений хранится в `scripts/media.py`. Шрифты Sofia Sans и Sofia Sans Extra Condensed лежат локально в `site/assets/fonts/` и подключаются через `site/fonts.css` (`font-display: swap` и preload).
