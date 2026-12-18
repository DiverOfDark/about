Announcements for "AppBahn, week two: the pipeline ate my week".

## telegram
[Неделя вторая](https://kirillorlov.pro/blog/2026-12-18-appbahn-week-2) отпускного эксперимента с [AppBahn](https://appbahn.cloud) 🚂

Ускорил запуск кластера для e2e тестов с четырёх минут до пяти секунд. А сами e2e в CI теперь идут 13 минут, хотя неделю назад шли 10 😅 Пока мы с Клодом возились со снапшотом виртуалки, другие агенты дописали ещё сотню тестов.

Похоже, агенты пишут код быстрее, чем я успеваю ускорять его проверку. Из 114 PR за неделю фич всего 23, всё остальное ушло в тесты и пайплайн.

Зато оно окупается. Три теста, которые «иногда падали», оказались настоящими багами, один сидел в моём же контроллере. Нажал бы retry и никогда бы не узнал.

Второй майлстоун при этом зарелизил: даёшь ссылку на Git-репо и имя базы, а AppBahn сам билдит, запускает приложение и выкатывает каждый новый пуш.

Следующую неделю хочу потратить на UI. Что вас больше всего бесит в интерфейсах Railway, Coolify и им подобных?

## linkedin
Week two of my vacation experiment: can one person with AI build a complex system at the quality I would accept at work?

This week I cut the setup of the Kubernetes cluster for my end-to-end tests from four minutes to five seconds. The end-to-end step in CI now takes 13 minutes. A week ago it took 10. While Claude and I were busy with the VM snapshot, other agents wrote a hundred more tests.

It looks like agents write code faster than I can speed up the checks for it. 114 pull requests got merged this week, and 23 of them were features. Tests and the pipeline took the rest.

It pays back, though. Three tests that "sometimes failed" turned out to be real bugs, and one of them sat in my own controller. With a retry button I would never have found it.

Milestone two is released: you give AppBahn a Git URL and the name of a database, and it builds the code, runs the app and rolls out every push.

Next week goes to the UI.

More details on my website: https://kirillorlov.pro/blog/2026-12-18-appbahn-week-2

What annoys you most in the UI of platforms like Railway or Coolify?
