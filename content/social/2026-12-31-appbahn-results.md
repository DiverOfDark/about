Announcements for "AppBahn, the results: four apps, zero Postgres".

Check before merging:
- no "I failed" wording here: the Postgres part is told as "didn't get there yet";
- «мы с Клодом смерджили 342 PR» counts from the first post (Dec 5) to Dec 30;
- «старые деплойменты снёс»: the old app folders are gone from the homelab repo;
- the bottleneck line (me, the pipeline, the i5-12400) follows the titles of weeks one and two and your message about the build server.

## telegram
Отпуск всё, [эксперимент с AppBahn](https://kirillorlov.pro/blog/2026-12-31-appbahn-results) тоже 🚂

За три с половиной недели мы с Клодом смерджили 342 PR и закрыли пять майлстоунов из четырнадцати. А главное, я уже перевёз на AppBahn свои приложения. Crier, e-ink дашборд, трекер посылок и голосовой ассистент теперь живут там. Старые деплойменты снёс, так что дороги назад нет 😅

До Postgres из шаблона руки так и не дошли. Все четыре приложения сидят на SQLite, что-нибудь перевезу попозже.

Больше всего удивил UI. Он получился очень отзывчивым, я такого вообще не ожидал.

Смешно вышло с узким местом. На первой неделе им был я, на второй пайплайн, а на последней обычный i5-12400. Под билды у меня один сервер, больше двух джоб параллельно он не тянет, и последнюю неделю я в основном ждал CI. Надо было закинуть денег в железо.

Дальше буду пилить по выходным, пока весь хоумлаб туда не переедет.

С наступающим! 🎄 А во что вы упираетесь с агентами: в себя, в пайплайн или в железо?

## linkedin
My vacation is over, and so is my experiment: can one person with AI build a complex system at the quality I would accept at work?

In three and a half weeks Claude and I merged 342 pull requests and closed five milestones of fourteen. And I already moved my own apps onto AppBahn: a news digest bot, the backend of my e-ink dashboard, a parcel tracker and my voice assistant. The old deployments are deleted, so there is no way back.

I didn't get to a Postgres from a template yet. All four apps use SQLite, and I will migrate something later.

The biggest surprise is the UI. It is extremely responsive, to a level I didn't expect.

The bottleneck kept moving. In week one it was me, in week two the pipeline, and in the last week a plain i5-12400. I have one server for builds, it runs two CI jobs in parallel, and I spent most of that week waiting for CI. I should have put more money into CI hardware.

One question stays open. A system of this size normally belongs to a team, and every company tries hard to avoid depending on a single person. With agents, one person does the work of that team and carries its responsibility alone. Maybe this is a hint why we haven't seen a 10x speedup from AI in enterprises. Agents write the code much faster, and the responsibility for it is still shared between the same people.

I will keep building it on the weekends, until it runs everything in my homelab.

More details on my website: https://kirillorlov.pro/blog/2026-12-31-appbahn-results

Happy New Year! What is your bottleneck with agents: you, the pipeline or the hardware?
