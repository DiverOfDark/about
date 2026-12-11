---
title: "AppBahn, week one: I am the bottleneck"
date: 2026-12-11
summary: "The first week of my vacation experiment: 67 pull requests, a Postgres from a template going Ready, and the parts that turned out hard. Spoiler: the hard part is me."
sources: appbahn-dev git log, docs/milestones.md, gh run list and runner list (checked 2026-12-11); public CHANGELOG.md and releases of DiverOfDark/AppBahn; appbahn.cloud demos
verify-before-publishing:
  - "since the last post" = since the numbers in the last post (45 PRs, appbahn-dev master at 2575e96, 2026-12-05 13:02) up to 2ed8d5e (2026-12-11 03:19)
  - "67 pull requests": 2575e96..2ed8d5e (112 in total); recount before merging
  - "eleven pull requests waiting": open stack #134-#150 on 2026-12-11
  - "17 to 27 minutes": the check job of the last four green CI runs; three self-hosted runners
  - test deltas: greps of master at 2575e96 and 2ed8d5e; the 19 end-to-end tests at the start were 2 in Rust plus 17 in Playwright
  - test counts: ~850 per CI run and 81% coverage are from the session logs (12-08/12-11); 133 end-to-end, 116 criteria, 61 of 254 requirement ids are greps of master
  - why the tests are not public: my guess, check the wording
  - the five-hour limit on 12-10: did "I've reset the limit" cost extra? If yes, the Budget section is wrong
  - Codex reviews every PR: is it on a paid plan? If yes, say so in Budget
  - milestone outline: docs/milestones.md as of 2026-12-11 (M0-M10, "Dates are not set yet")
  - "all of milestone two in one day" and the ffmpeg story: from the session logs, 12-10 and 12-11
---

One week of the [vacation experiment](/blog/2026-12-07-appbahn-experiment) is done. Quick reminder: I want to check if one person with AI can build a complex system with the quality I would accept at work. The system is [AppBahn](https://appbahn.cloud), my own little Railway for the homelab.

## What got done

- 67 merged pull requests since the last post, 112 in total;
- milestone one is done: you apply one small Postgres object and get a running database on CloudNativePG, plus a Secret with its connection details;
- two releases, [0.0.3 and 0.0.4](https://github.com/DiverOfDark/AppBahn/blob/master/CHANGELOG.md), with signed images and a Helm chart;
- a web UI with login through OIDC, the template catalog and the instances;
- the `render` and `lint` commands, so a template can be checked locally before it reaches the cluster.

![The AppBahn catalog in the web UI: six templates, each with its generated CRD, all Ready](/img/blog/appbahn-week-1-1.jpg)

My favourite part: every screenshot here comes from a demo the end-to-end tests record by themselves. A test applies the YAML, clicks through the UI, and the clip lands on the [site](https://appbahn.cloud/blog/outputs-any-app-can-read/).

![The instances page: orders-db, a Postgres, Ready after 30 seconds](/img/blog/appbahn-week-1-2.jpg)

The tests, since quality was the whole point. Since the last post:

- Rust tests went from 129 to 460;
- end-to-end tests from 19 to 133, all of them now in Rust, against a fresh k3s cluster;
- the pipeline's own self-tests from 28 to 57;
- acceptance criteria proven by a test from 25 to 116, covering 61 requirements instead of 9.

In total, every pull request now runs about 850 tests. On top of that, Codex reviews every pull request, so a second AI from another company looks at what the first one wrote. Not bad for a week 😅

## I am the bottleneck

In the first post I promised to review what each change does and why, and to read the risky code line by line. Well. About 47 thousand lines of Rust in three weeks, and reading code at that pace is simply impossible.

Reviewing intents turned out to be hard too. On Wednesday the agents cut milestone two into slices and implemented all of them, as a stack of pull requests, in one day. Reviewing it is taking me the rest of the week. Every slice I open turns into a product question: who maintains the template catalog, do we need this option at all. Usually the answer is a simpler design, which is great. It is also slow.

So now eleven pull requests wait for me. The agents are done, the checks are green, and the queue is me.

A small detail: the source code is public, the tests are not. With AI, the code is the cheap part. The specs and the tests are what took the thinking.

## Keeping it simple is hard

The CI pipeline is the best example. It is a mix of Nix, cargo, custom Rust tools and pnpm. For what it does, it is super effective: it builds only what changed, reuses test results when their inputs did not change, records the demos and publishes releases. But try to find where one check is defined. I get lost myself.

Agents happily add code. They rarely remove it. So I added two skills for that: `sweep` removes dead and duplicated code without changing behaviour, and `descope` looks for requirements that cost the most code for the least value and offers to drop them. Eleven of the pull requests since the last post were pure cleanup.

## CI matters a lot

With AI, CI is the real reviewer. Every pull request runs everything: lints with zero warnings, unit tests, the end-to-end tests on k3s, the demos. It runs on three self-hosted GitHub runners in my homelab, and one run takes 17 to 27 minutes.

That is fine for one pull request. With a stack of eleven, fixing something at the bottom means a rebase and a rerun of everything above it, and then I wait hours for green. Sometimes there is a conflict, and I can't even review the next one before it is rebased.

So a good part of the week went into making the pipeline do less. Test results are reused while their inputs don't change, and that alone took the sandboxed checks from about 10 minutes to 31 seconds. A docs-only change now skips the end-to-end tests.

And one fun bug. The demo tests timed out in CI and passed on my desktop. The runner has 4 cores and 8 GB, and ffmpeg started a thread for every CPU it could see on the host, then spun: one clip took up to 250 seconds to join, locally 1 to 4. One ffmpeg thread fixed it.

## How do I even measure quality?

Honestly, I am not sure which metrics to track. Right now every requirement (FR/NFR) gets acceptance criteria, every criterion gets a test with the same id, and one command shows what is proven. The specs list about 250 requirement ids, and 61 of them already have tests.

It works for now. Will it scale to a thousand criteria? I don't know yet.

## Budget

The regular 100 € Claude subscription is enough. I hit the five-hour limit once, on the day six agents worked on milestone two in parallel. Everything else fit in.

## What is next

The whole plan has eleven milestones, and two of them are done:

- M0, the walking skeleton: the binary, the UI, the site, the pipeline and the releases, each in its smallest version;
- M1, the core controller: a template becomes its own CRD, and an instance of it becomes running objects plus a Secret with the outputs.

Milestone two is the big one: more templates (Valkey, RabbitMQ, Kafka, buckets), Postgres backups, sharing between namespaces, and apps from Git through [GitImage](/blog/2026-11-22-gitimage). Most of it is already in that stack of eleven pull requests, waiting for me. This one also puts AppBahn on my homelab for real.

After that, roughly:

- M3, versioning: a new template version rolls out in waves, dev, then staging, then prod, and pauses by itself when something breaks;
- M4, releases for apps: history, rollback and promotion;
- M5 and M6, the UI grows up: forms for every template, then a canvas where you wire an app to its database with a line, like in Railway;
- M7, observability and network isolation between projects;
- M8, preview environments: a pull request gets its own URL and its own database, and GitImage moves into AppBahn;
- M9, one UI for several clusters;
- M10, backups and restores with Velero.

You may notice the UI only grows up in M5 and M6, and that's on purpose. I know a good UI and UX will be one of the biggest and hardest parts of the whole thing. So for now I am honestly procrastinating on it and building the technical foundation first. The UI that exists today, the catalog and the instances, is enough to see what is going on.

There are no dates on any of these, and three weeks of vacation won't cover them all 😅 The finish line is still December 31: one of my real apps on the homelab, on a Postgres from an AppBahn template.

If you have built something with AI agents: how do you measure if the result is any good? I would love to hear what you track.
