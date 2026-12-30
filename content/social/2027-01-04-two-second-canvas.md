Announcements for "A two-second test on an overloaded runner made my UI fast".

Check before merging:
- «На десктопе тест проходил» / "On my desktop the test passed": inferred from the full local runs in the pull requests; check it;
- 0.25–1.2 s is the range of ten runs on three CPU cores (appbahn-dev #384);
- the texts leave out the ending of the post (the test now runs alone, after the others).

## telegram
[Новый пост в блоге](https://kirillorlov.pro/blog/2027-01-04-two-second-canvas) (на английском) ⏱

В AppBahn есть требование: канвас на 50 нод открывается за две секунды. На десктопе тест проходил, а в CI падал. Раннер там был загружен так, что load average доходил до 155 на 12 ядрах 😅

Проще всего было поднять лимит до пяти секунд. Лимит я оставил и попросил Клода искать, куда уходит время.

Нашлось много. Закрытая командная палитра рендерила все свои команды. А бэкенд спрашивал у Kubernetes про права по одному вопросу за раз, и 137 вопросов уходили за 118 заходов. Теперь их два.

В итоге на трёх занятых ядрах канвас открывается за 0.25–1.2 секунды. На быстрой машине я бы всё это просто никогда не заметил.

А у вас перф-тесты гоняются в CI, или «на глаз и так быстро»?

## linkedin
AppBahn's spec has one line about speed: a canvas of 50 nodes shows within 2 seconds.

On my desktop the test for it passed. In CI it failed, on a runner with a load average of 155 on 12 CPUs.

The easy fix was a higher limit. I kept the two seconds and asked Claude to find where the time goes.

It found a lot. A closed command palette was rendering every command it knows. And the backend asked Kubernetes about permissions one question at a time: 137 questions in 118 rounds. Now it takes 2 rounds.

On three busy CPU cores the canvas now shows in 0.25 to 1.2 seconds. On a fast machine I would never have noticed any of this.

More details on my website: https://kirillorlov.pro/blog/2027-01-04-two-second-canvas

Do you run performance tests in CI, or is it "feels fast enough" for you too?
