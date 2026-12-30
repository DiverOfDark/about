Announcements for "One person can do a team's work now. Who carries the team's responsibility?".

Check before merging:
- this replaces the standalone channel draft (2027-01-04-one-person-team); the texts now announce the blog post;
- the opinion is yours in my words, and it stays general: nothing about your employer. The closing question asks readers how they would solve it (your change of 2026-12-30);
- numbers: 342 pull requests, about 14 a day, 120 thousand lines of Rust (appbahn-dev master at 4846035, 2026-12-30);
- the three ideas are the list from the post's "What I don't know", told as prose (social texts carry no bullet lists);
- the post has no image, so Telegram sends the text with a preview card.

## telegram
После эксперимента с AppBahn у меня остался один вопрос, и он вообще про людей 🤔 Написал про него [отдельный пост](https://kirillorlov.pro/blog/2027-01-08-one-person-team) (на английском).

За отпуск мы с Клодом смерджили 342 PR. Там 120 тысяч строк на Rust, и большую часть я ни разу не открывал. Раньше на такой объём нужна была команда.

А в любой компании стараются от одного человека не зависеть. Для этого есть ревью, бас-фактор и коллеги, которые подхватят, пока ты в отпуске. С агентами один человек делает работу целой команды. И отвечает он теперь тоже один, за всё, за что раньше отвечала команда.

Забавно, что знание кода тут уже не проблема. Каждая сессия агента начинает с нуля, как новичок в первый рабочий день, и так раз 14 в день. Всё нужное лежит в репе. А вот решения, ответственность и доверие к зелёным тестам остались в одной голове.

Может, поэтому мы и не видим в энтерпрайзе обещанного ускорения в 10 раз. Код агенты пишут быстрее, а ответственность за него по-прежнему делят те же люди.

Идей у меня пока три. Можно посадить рядом второго человека, чтобы он ревьюил спеки и критерии, а код не ревьюить вообще. Тогда это снова команда, и работает она в темпе людей. Можно унести ответственность в пайплайн: решают проверки, а люди пишут для них правила. С доверием это помогает, с решениями уже хуже. А можно дать каждой небольшой системе одного владельца и честно принять бас-фактор в единицу.

Что из этого сработает, я не знаю. А как бы вы это решали?

## linkedin
My vacation experiment with AppBahn left me with one question, and it is about people.

In three and a half weeks Claude and I merged 342 pull requests. That is 120 thousand lines of Rust, and I have never opened most of them. A while ago this amount of work needed a team.

Every company tries hard to avoid depending on a single person. That is what code review, the bus factor and colleagues who cover your vacation are for. With agents, one person does the work of a whole team. And that person is now also responsible, alone, for everything the team used to be responsible for.

The funny part: knowledge of the code is no longer the problem. Every agent session starts from zero, like a new hire on the first day, about 14 times a day. Everything it needs is in the repo. Decisions, accountability and trust in the green tests still sit in one head.

Maybe this is why we haven't seen the promised 10x speedup in enterprises. Agents write the code faster, and the responsibility for it is still shared between the same people.

I have three ideas so far. A second person could review the specs and the criteria, and nobody reviews the code. Then it is a team again, and it moves at the speed of people. The responsibility could move into the pipeline: the checks decide, and people write the rules for the checks. That helps with trust, and much less with decisions. Or every small system gets one owner, and the company accepts a bus factor of one for it.

I don't know which of these works.

More details on my website: https://kirillorlov.pro/blog/2027-01-08-one-person-team

How would you solve this?
