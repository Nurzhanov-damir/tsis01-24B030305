# AI workflow and agentic review

## Context given to the agent
Assignment screenshot, submission guide, lecture slides, repository template, personal facts supplied by the author and the generated repository. Exchanges: ai/exchange-01.md to exchange-06.md. Tool: Claude (claude.ai), Claude Sonnet 5.5.

## Review findings
Decisions and reasons are the author's.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Darker focus outline | accepted | При контрасте ниже 3:1 тем, кто пользуется клавиатурой, трудно увидеть, где сейчас фокус. | commit "Apply refactoring and review findings"; src/css/style.css; T-29 |
| R-02 | Close menu with Escape and return focus | accepted | Пользователь ожидает, что Escape закроет меню и вернёт его на кнопку. | commit "Apply refactoring and review findings"; src/js/main.js; T-30 |
| R-03 | Hide language buttons without JavaScript | accepted | Кнопка, которая видна, но не работает, вводит посетителя в заблуждение. | commit "Apply refactoring and review findings"; src/css/style.css; T-31 |
| R-04 | Exit code 1 when a test fails | accepted | Без кода выхода 1 автоматическая проверка посчитает проваленные тесты успешными. | commit "Apply refactoring and review findings"; docs/evidence/run_tests.py |
| R-05 | Add Content-Security-Policy | accepted | Дешёвая дополнительная защита, но после добавления нужно проверить сайт на хостинге. | commit "Apply refactoring and review findings"; src/index.html; T-32 |
| R-06 | Choose language from browser settings | rejected | Английский по умолчанию даёт всем одинаковое первое открытие, а язык можно переключить кнопкой. | src/js/main.js unchanged |
| R-07 | Show the status of each course | corrected | Вместо статуса у каждого курса список разделён на «Пройденные» и «Текущие»: так сразу видно, что требование выполнено. | commit "Apply refactoring and review findings"; src/index.html; T-33 |
