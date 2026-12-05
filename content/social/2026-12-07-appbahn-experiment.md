Announcements for "AppBahn: my vacation experiment with AI".

## telegram
[Новый пост в блоге](https://kirillorlov.pro/blog/2026-12-07-appbahn-experiment) (на английском) 🚂

С понедельника я в отпуске до конца года, и, как водится, проведу его за пет-проектом 😅 Но в этот раз это эксперимент: может ли один человек с AI построить сложную систему с качеством, которое я бы принял на работе?

Строю [AppBahn](https://appbahn.cloud), свой маленький Railway для хомлаба: пишешь «Postgres, small, 10 GiB» и получаешь базу и Secret с доступами. Начал я с процесса: спеки и критерии приёмки пишу и апрувлю я, код пишет Claude на обычной подписке за 100 баксов, а пайплайн не пропускает ни одного варнинга.

Цель к 31 декабря: одно из моих реальных приложений в хомлабе работает на Postgres из шаблона AppBahn. Каждую пятницу буду писать сюда, что смерджилось и что поймали проверки.

[Код на GitHub](https://github.com/DiverOfDark/AppBahn)

А вы пробовали в одиночку с AI собрать что-то большое? Где всё начало разваливаться?

## linkedin
From Monday I am on vacation until the end of the year, and I am spending it on an experiment: can one person with AI build a complex system, at the quality I would accept at work?

I have spent years on CI/CD and developer experience, so my bet is that the same guardrails that keep teams from breaking things work for AI agents too. I write the specs and approve the acceptance criteria. The AI writes all the code, on my regular $100 Claude subscription. Every criterion becomes a test, and one command runs every check with zero warnings allowed.

The project is AppBahn, my own small Railway for Kubernetes: write "Postgres, small, 10 GiB" and get a database plus a Secret with its connection details.

The finish line for December 31: one of my real homelab apps runs on a Postgres created from an AppBahn template. At the end I'll write up the results with real numbers: what got merged and what the checks caught.

More details on my website: https://kirillorlov.pro/blog/2026-12-07-appbahn-experiment
Code: https://github.com/DiverOfDark/AppBahn

Have you tried building something big alone with AI? Where did it start to fall apart?
