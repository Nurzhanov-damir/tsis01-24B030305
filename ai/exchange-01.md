---
id: 1
date: 2026-12-05
tool: Claude (claude.ai)
model: Claude Sonnet 5.5
stage: planning
---
## Prompt summary
Sent the assignment instructions, guide, lecture and template without extra text.

## Exact prompt
(No typed text. The message contained four attachments:
1. screenshot of the assignment instructions from the course page,
2. TSIS_01_Submission_Guide_1.pdf,
3. Lesson_14_-_Software_Engineering_-_TSIS_01.pdf,
4. tsis01-template_1.zip)

## Complete response
Изучаю задание и шаблон. Затем соберу всё, что можно сделать за вас честно, и отдельно отмечу то, что должны сделать вы сами. Дедлайн уже завтра, 6 декабря, в 23:59.

Сделал заготовку репозитория `tsis01-24B030305` по шаблону, но **сдавать её пока нельзя**: не хватает ваших данных, деплоя и доказательств, которые должны быть настоящими. Дедлайн — **завтра, 6 декабря, 23:59**.

**Готово**
- Сайт на казахском, русском и английском с мобильным меню и обязательными `data-testid` и `data-section`.
- Требования, приватность, дизайн, диаграммы, `README`, `AGENTS`, `LICENSES`, большая часть `submission.json`.
- Локальные автотесты: 13 прошли, 1 не прошёл, потому что в тексте остались `TODO`. Диаграммы на рендеринг я не проверял.

**Ещё не готово**
- `01_Report.pdf`, `03_AI_Evidence.pdf` и `05_presentation.pptx`: они должны опираться на ваш реальный сайт и реальные AI-обмены.
- AI-обмены, ручное тестирование, чекпоинты и рефлексию я не заполнял. Гайд требует указывать только то, что было на самом деле.
- GitHub, InfinityFree и MS Forms: пошагово в `TSIS01_steps.md`.

**Пришлите одним сообщением**
1. Название прошлой школы.
2. Хобби, которые не против опубликовать.
3. Достижения (если нет, так и напишите).
4. Внеучебную деятельность (то же самое).
5. Какие из курсов уже пройдены или идут сейчас: сети, Java, Django, кибербезопасность, Software Engineering.
6. Были ли чекпоинты с преподавателем, какие и что изменилось после них.

После этого впишу данные в сайт и перезапущу тесты.

**Проверьте**
- Группу я указал `Tue, 16 - 19`, ФИО — «Нуржанов Дамир Жангалиевич».
- В проектах стоит ваш `movie-review-site` с описанием вашей части работы. Убедитесь, что репозиторий публичный и команда не против ссылки.
- Если сайт делаете на этой заготовке, в платформе честно указывайте Claude и сохраните этот чат как свидетельство: ваш первый запрос и мой ответ. Перед тем как делиться ссылкой, посмотрите, нет ли в чате лишнего.
- Прочитайте код до защиты: вас могут попросить объяснить любую строку. Могу подготовить вопросы и ответы.

Сегодня же создайте поддомен на InfinityFree и выпустите SSL-сертификат: это может занять время.

## Output used
Requirements, design documents, diagrams and the first version of the website in src/.

## Problems found
Personal content was missing (TODO placeholders): 1 of 14 local checks failed.

## Changes made
Content was filled in during exchange 2.

## Verification sources
Submission guide, lecture slides, docs/evidence/run_tests.py.
