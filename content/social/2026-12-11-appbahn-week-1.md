Announcements for "AppBahn, week one: I am the bottleneck".

## telegram
[Неделя первая](https://kirillorlov.pro/blog/2026-12-11-appbahn-week-1) отпускного эксперимента с [AppBahn](https://appbahn.cloud) 🚂

Что сделано: 67 PR с прошлого поста, готовы 2 майлстоуна из 11. Главное: применяешь маленький YAML и через 30 секунд у тебя Postgres и Secret с доступами. Два релиза. Тестов: Rust 129 → 460, e2e 19 → 133 на живом k3s, всего на каждый PR ~850.

Что оказалось сложным:
— бутылочное горлышко теперь я. Код ревьюить невозможно, даже ревью интентов тяжёлое. Агенты сделали весь второй майлстоун стеком PR за один день, а я его ревьюю всю неделю 😅
— держать всё простым. CI — микс из nix, cargo, своего Rust-кода и pnpm: эффективно, но разобраться тяжело;
— стек из 11 PR: поправил что-то внизу — ребейз и перезапуск CI всего сверху, на self-hosted раннерах это часы;
— непонятно, какие метрики качества смотреть. Сейчас требования → критерии → e2e тесты, но как это масштабируется?

А UI/UX будет самой большой и сложной частью, так что пока честно прокрастинирую и строю фундамент.

Подписки Claude за 100 € хватает.

А вы как меряете качество того, что написали агенты?

## linkedin
Week one of my vacation experiment: can one person with AI build a complex system at the quality I would accept at work?

What got done since my last post: 67 merged pull requests, the first milestone (apply one small YAML, get a running Postgres and a Secret with its connection details in 30 seconds), two releases, and a lot of tests: Rust tests went from 129 to 460 and end-to-end tests on a real k3s cluster from 19 to 133. Every pull request now runs about 850 tests.

What turned out hard:
- I am the bottleneck. Reading the code is impossible at this pace, and even reviewing intents is hard. The agents implemented the whole second milestone as a stack of pull requests in one day; reviewing it takes me the week.
- Keeping it simple. The CI pipeline mixes Nix, cargo, custom Rust tools and pnpm. It is very effective, and very hard to navigate.
- CI time. In a stack of eleven pull requests, a fix at the bottom means a rebase and a rerun of everything above it, on self-hosted runners.
- Measuring quality. Today it is requirements, acceptance criteria and an end-to-end test per criterion. I am not sure it scales.

And I know a good UI and UX will be one of the biggest and hardest parts, so for now I am procrastinating on it and building the technical foundation first.

Next: milestone two of eleven, with more templates and apps from Git, then a real app of mine on the homelab by December 31.

The regular 100 € Claude subscription is enough.

More details on my website: https://kirillorlov.pro/blog/2026-12-11-appbahn-week-1

If you build with AI agents: what do you track to know the result is any good?
