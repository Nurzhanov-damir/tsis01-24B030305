---
id: 4
date: 2026-12-05
tool: Claude (claude.ai)
model: Claude Sonnet 5.5
stage: debugging
---
## Prompt summary
The hosted site still showed TODO placeholders after the content update.

## Exact prompt
а чё у меня на сайте до сих пор это

(Attachment: screenshot of the Activities section showing "TODO" text.)

## Complete response
Это значит, что браузер получает **старый `js/i18n.js`**: весь текст берётся из него. Либо файл не заменился, либо в браузере остался кэш.

**1. Проверьте, что отдаёт сайт**

Откройте `https://24b030305.infinityfreeapp.com/js/i18n.js` и нажмите **Ctrl+F5**. Затем **Ctrl+F** и поищите `TODO`.

- **`TODO` не найден:** на сервере уже новый файл. Откройте сайт в режиме инкогнито.
- **`TODO` найден:** на сервере старый файл, переходите к шагу 2.

**2. Замените файл**
1. Скачайте **последний** `tsis01-24B030305.zip` из этого чата. Старые архив и папку лучше удалить, чтобы не перепутать: у них одинаковые имена.
2. Распакуйте и откройте `src/js/i18n.js` блокнотом. Внутри должно быть `Аксай`, а `TODO` быть не должно.
3. В File Manager зайдите в `htdocs/js`, **удалите** старый `i18n.js` и загрузите новый.
4. Так же замените `htdocs/index.html` файлом из `src`.
5. Откройте сайт и нажмите **Ctrl+F5**.

Следите, чтобы новый файл попал именно в `htdocs/js`, а не прямо в `htdocs`, и назывался `i18n.js`, а не `i18n (1).js`.

Если `TODO` останется, пришлите скриншот папки `htdocs/js`, где видны размер и дата файла.

## Output used
The steps for checking the served i18n.js and clearing the cache.

## Problems found
The browser was getting an old version of the content. It was not established whether the cause was the file on the server or the browser cache.

## Changes made
No code change. The author then checked the new file and reported that the site works.

## Verification sources
Author's check of https://24b030305.infinityfreeapp.com.
