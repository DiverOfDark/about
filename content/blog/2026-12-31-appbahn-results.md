---
title: "AppBahn, the results: four apps, zero Postgres"
date: 2026-12-31
status: scheduled
summary: "My vacation experiment is over: 342 pull requests, five milestones of fourteen, and four of my real apps running on AppBahn. The Postgres part of my finish line is still ahead, and I call it a success."
sources: appbahn-dev master at 4846035 (2026-12-30 19:07), docs/milestones.md, docs/process/ai-development.md, pull requests #376, #380, #381, #384, #420, the CI report comment on #376, CI run 52804073905 (all checked 2026-12-30); homelab k3s-apps/appbahn.yaml, k3s-userapps/appbahn-apps and PRs #2006, #2034, #2035, #2051, #2052, #2059-#2062, #2086, #2098; releases of DiverOfDark/AppBahn
verify-before-publishing:
  - THE VERDICT IS YOURS. I wrote "yes, with one question left open" and "I call it a success". On 2026-12-30 you said you wouldn't say you failed, so the post says "still ahead of me" where it said "missed". Change the title, the summary and the Verdict section if you see it differently
  - the finish line, checked 2026-12-30: `kubectl get postgres.templates.appbahn.cloud -A` returns nothing; all four apps use `sqlite://` on an AppBahn Volume; k3s-apps/appbahn.yaml installs the chart from master of appbahn-dev. If you move one app to a Postgres or install 0.0.7 before publishing, the section "The finish line" and the title change
  - no Budget section: I don't know if the 100 € subscription held for the whole vacation. Add one line
  - "342 merged pull requests since the first post, 387 in total": commits on appbahn-dev master, 2575e96..4846035, counted as in the weekly posts. More may land on Dec 31
  - "five releases during the vacation": 0.0.3 (Dec 9), 0.0.4, 0.0.5, 0.0.6, 0.0.7 (Dec 30)
  - "five milestones of fourteen": M0 to M4 marked done in docs/milestones.md, M5 to M13 open
  - "eleven templates": the folders of catalog/ (last post said ten; remote-secret is new)
  - lines: Rust in backend and tests 119,997 (78,929 at week two); .svelte and .ts files 25,970 (2,329 at week two, 1,811 at week one)
  - tests: the same greps as in the weekly posts. Rust 129 (first post) to 1,025; end-to-end 19 to 430. "1,420 tests", "434 criteria with a passing test, 24 checked by hand, 2 not checked yet" are from the CI report on #376
  - the weekly posts counted criteria by grep (116, then 178; today 326). The CI report counts 434. I used the CI report's number here and gave no delta
  - "about 70% of the criteria proven in Rust": 236 of the 326 criterion ids tagged in Rust tests are in tests/e2e
  - "about 45 minutes": the check job of run 52804073905 took 44 minutes; the other full runs of Dec 30 took 46 to 58 minutes as whole workflows. "two hours of test time" is the End-to-end row of the CI report (418 tests, 2h00m)
  - "a docs change reruns nothing": on #376 all 418 end-to-end results were reused
  - the hardware paragraph is from your message of 2026-12-30 (one build server, i5-12400 with 64 GB, two jobs in parallel, the last week mostly waiting). "six-core" is the i5-12400's core count. Week one said "three self-hosted runners" with 4 cores and 8 GB each: fine as history, but check the two don't read as a contradiction
  - "41 of 161 were features, 54 were fixes": pull request titles since the last post (7fc694d..4846035)
  - "an agent can make a unit test pass in many ways" is my argument for the upside-down pyramid; replace it with yours
  - "0.25 to 1.2 seconds on three busy CPU cores": 10 runs in #384 (247 to 1228 ms). Since #420 that test runs alone, after the others
  - the section "The question I can't answer" is your idea five, kept general. Nothing about your employer is in it; check the wording anyway
  - dogfooding dates: homelab #2006 (Dec 20, AppBahn from master), #2034 (Dec 22, crier), #2051/#2052 (Dec 23, the dashboard), #2059/#2060 (Dec 24, trackhound and the voice assistant)
  - "paid off on the very first day": homelab #2016, merged Dec 20, says both were found by running AppBahn master on the homelab. "The tests could never find these two" is my conclusion
  - "A lot is not done yet": M5 to M10 and M12 of docs/milestones.md in plain words; I left out catalog depth (M11) and docs by audience (M13)
  - "these weeks went this fast because every decision was mine alone" and the 10x hint are your idea in my words; the same hint is now in the channel draft 2027-01-04-one-person-team
  - the post announces two later texts, as you asked on 2026-12-30: the canvas hunt (draft 2027-01-08-two-second-canvas) and the one-person question (so far a channel draft, 2027-01-04-one-person-team; "write about" fits a channel post or a blog post)
  - the palette and the "137 questions in 118 rounds, now 2" are from appbahn-dev #380 and #381
  - both screenshots are frames of the demo the tests record (site/public/demos/dev-and-prod.webm): demo project "cafe", demo user. The post about milestone four is not live on appbahn.cloud yet (404), so I did not link it
---

Today is the last day of my vacation, so the [vacation experiment](/blog/2026-12-07-appbahn-experiment) is over. The question was: can one person with AI build a complex system, with the quality I would accept at work? The system is [AppBahn](https://appbahn.cloud), my own little Railway for the homelab.

Short answer: yes, with one question left open. The long answer is below.

## Eating my own dog food

On December 20 I installed AppBahn on my homelab and started dogfooding it. Two days later the first of my real apps moved there, and by December 24 there were four:

- [crier](https://github.com/DiverOfDark/crier), which sends me a digest of Hacker News and Lobsters to Telegram;
- the backend of my [e-ink dashboard](/blog/2026-05-09-e-ink-dashboard);
- trackhound, my parcel tracker;
- the backend of my voice assistant.

Each of them is one `WebApp` object with a Git URL. AppBahn builds it, runs it at its own HTTPS address, gives it a volume and its secrets, and rolls out every push. The [manifests](https://github.com/DiverOfDark/homelab/tree/master/k3s-userapps/appbahn-apps) are public, and the old deployments are deleted. These apps have no way back 😅

Dogfooding paid off on the very first day. The bucket class in my cluster deleted buckets that AppBahn promised to keep. And my own backup policy added a second backup schedule to every Postgres that AppBahn already backs up. The tests could never find these two: they only show up in a cluster that somebody has lived in for years.

## The finish line

On day one I wrote it down: one of my real apps on the homelab runs on a Postgres created from an AppBahn template, installed from a public release.

Now the sad part 😅 All four apps keep their data in SQLite. So the number of Postgres databases from an AppBahn template in my homelab today is zero. The template works: the tests create a database, back it up and restore it on every pull request. I just didn't get there yet, and I will migrate something onto it later.

And my homelab runs every commit of `master`, built right in the cluster by [GitImage](/blog/2026-11-22-gitimage). The public release [0.0.7](https://github.com/DiverOfDark/AppBahn/releases/latest) came out yesterday from the same commit.

So two points of the finish line are still ahead of me. The thing it was meant to check did happen: my real apps moved, and they run there every day.

## What got built

- 342 merged pull requests since the first post, 387 in total;
- five releases during the vacation;
- five milestones of fourteen are done. The last two are the UI: you create, edit and delete everything from forms, with zero lines of YAML, and every environment of a project is a canvas where you wire an app to its database by dragging one onto the other;
- eleven templates in the catalog;
- about 120 thousand lines of Rust, tests included, and 26 thousand lines of UI. Two weeks ago the UI had 2 thousand 😅

![The AppBahn canvas of the demo project cafe: the app shop wired to two Kafka topics and a Postgres, with its Kubernetes objects unfolded next to it and its outputs in a sidebar](/img/blog/appbahn-results-1.jpg)

Two environments of one project can be compared side by side:

![Compare cafe: prod against dev. One instance differs, shop has two replicas in prod and one in dev, and uses another Kafka topic](/img/blog/appbahn-results-2.jpg)

And the tests, since the first post:

- Rust tests went from 129 to 1,025;
- end-to-end tests from 19 to 430;
- every pull request now runs 1,420 tests.

## What made it work

**Requirements with ids.** Every requirement in the spec has an id, like UI-8. It has acceptance criteria, UI-8/a and UI-8/b. I approve the criteria before any code exists, and then the agent writes a test with the same id for each of them. A criterion that names no check fails the pipeline.

Every pull request gets a comment with a small table: 434 criteria with a passing test, 24 checked by hand, 2 still waiting. So I read the specs, the criteria and that table. The agent can write "done" as often as it likes, the table decides.

This is the one thing I would take to any project with agents. When the requirements are tracked, agents can carry a surprising amount of work.

**The testing pyramid, upside down.** The classic advice is many unit tests and a few end-to-end tests. Mine went the other way: 430 of the 1,025 Rust tests are end-to-end. They run against a real k3s with a dozen operators, and the UI ones click through a real browser. About 70% of the criteria proven in Rust are proven there.

It pays off. An agent can make a unit test pass in many ways, and it is much harder to fake a database that answers. These tests found a claim on a shared database that was never released, an operator that got throttled into restarts, and canvas nodes that were still sliding to their place while the arrows between them were already drawn.

The price is time. The end-to-end tests add up to two hours of test time, and a full check of a pull request takes about 45 minutes. Two weeks ago it took 18 to 25. Results are reused while the inputs of a test stay the same, so a docs change reruns nothing.

**Speed as a side effect.** One criterion says that a canvas of 50 nodes shows within 2 seconds. Its test kept failing on an overloaded CI runner. The limit stayed, and the search for the lost time found things I would never have looked for. A closed command palette was rendering every command it knows. The backend asked Kubernetes about permissions one question at a time: 137 questions in 118 rounds. Now it takes 2.

Three pull requests later the canvas shows in 0.25 to 1.2 seconds on three busy CPU cores. The whole UI is extremely responsive now, to a level I didn't expect. A fast desktop hides problems like these, and a slow runner makes them big enough to see. I will write about that hunt a bit later.

## What it cost

I am still the bottleneck. That was the conclusion of week one, and it holds: every slice turns into a product question, and those are mine to answer.

The pipeline still eats most of the work. Since the last post, 41 of 161 pull requests were features and 54 were fixes.

And the hardware. I have one server that is good enough for builds, an i5-12400 with 64 GB of RAM, and it runs two CI jobs in parallel. A full check takes about 45 minutes, so in the last week I spent most of my time waiting for the pipeline. With more money in CI hardware I could have been faster. The bottleneck moved once more: first it was me, then the pipeline, and now it is a six-core CPU 😅

And the plan. Fourteen milestones, five done, in three and a half weeks of full-time vacation with agents working in parallel. Nine are left, and from January I am back to weekends 😅

## The question I can't answer

"The quality I would accept at work" has a second half, and I did not think about it on day one.

At work a system of this size belongs to a team. People review each other. Somebody goes on vacation and the others still know how it works. Every company tries hard to avoid depending on a single person.

With agents, one person does the work of that team. The same person is now responsible for everything the team was responsible for, alone, including 120 thousand lines of Rust that I have mostly never read. I have no idea yet how to make this enterprise ready. Put a second person next to me to review the specs? Then it is a team again, and it moves at the speed of people.

There is a conflict in it. Shared responsibility makes a project safe. One person who decides everything makes it fast, and these weeks went this fast because every decision was mine alone. Maybe this is also a hint why we haven't seen a 10x speedup from AI in enterprises. The agents write the code much faster, and the responsibility for it is still shared between the same people, at the speed of people.

I will write about this one a bit later too.

## The verdict

One person with AI can build a complex system. It is running four of my apps right now. The quality holds as long as the requirements are tracked and the tests are real. Who owns the result is the part I still have to figure out.

## What is next

The vacation is over, and AppBahn stays. I will try to keep building it on the weekends, and I will keep dogfooding it. The state I want to reach: AppBahn runs all of my apps on the homelab.

A lot is not done yet:

- versions of a template that roll out in waves and pause by themselves when something breaks;
- releases for apps, with history, rollback and promotion from dev to prod;
- monitoring, and network isolation between projects;
- preview environments for pull requests;
- one UI for several clusters;
- backups and restores for volumes;
- an `appbahn connect` command that opens a database from my desktop.

The code is on GitHub: [github.com/DiverOfDark/AppBahn](https://github.com/DiverOfDark/AppBahn).

Happy New Year, see you next year!
