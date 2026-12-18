---
title: "AppBahn, week two: the pipeline ate my week"
date: 2026-12-18
summary: "The second week of my vacation experiment: 114 pull requests, an app deployed from a Git URL with its database, and 23 of those pull requests were features. The rest went into the tests and the pipeline."
sources: appbahn-dev git log, docs/milestones.md, docs/adr/0017 and 0018, pull requests #157, #177, #181, #200, #204, #209, #232, #242-#246, #263, #270, gh run list (all checked 2026-12-18); homelab PRs #1941, #1957; releases of DiverOfDark/AppBahn; appbahn.cloud
verify-before-publishing:
  - the title and the "pipeline ate my week" angle are my pick from the commit log; change them if your week felt different
  - "since the last post" = appbahn-dev master from 2ed8d5e (2026-12-11 03:19) to 7fc694d (2026-12-18 16:32); "114 pull requests" and "226 in total" are commits on master, counted the same way as last week
  - HOLD until milestone two is released: the post says "milestone two is released" and links to releases/latest. On 2026-12-18 the newest public release was still 0.0.4 (Dec 10). Add the version number to that bullet if you like
  - all numbers are frozen at 2026-12-18 16:32 (7fc694d). If the release comes days later, either recount or change the date and the file name to the publishing day
  - "What is next": M5 (the UI) moves ahead of M3 and M4, as you told me on 2026-12-18. docs/milestones.md still lists them in the old order. The M5 target is its exit criterion from that file
  - "zero open pull requests": gh pr list on 2026-12-18 at 17:40; recount before merging
  - test deltas: the same greps as last week, at 2ed8d5e and 7fc694d; requirement ids in the specs went from 254 to 261
  - "about 1,100 tests and checks": the Allure report of run 50327587226 lists 1115 results; the CI comment on #271 counts 1066 tests
  - "23 of 114 were features": pull request titles that start with feat; fix 28, test 17, refactor 16, docs 8, ci 8, chore 7, perf 5, build 2
  - "3 minutes 50 seconds" and "about five seconds": ADR 0017 (CI run of 2026-12-13, and the restore measured with the snapshot unpacked)
  - "I wanted the whole suite under five minutes": from the session logs; keep it only if you want that target public
  - the end-to-end step in CI: 592 s on 2026-12-13 (177 tests), 762 to 989 s in three full runs on 2026-12-18 (236 tests); test times add up to 45m50s in the CI report, and CI runs 4 at a time
  - check job: 3.6 to 4.9 minutes when results are reused, 18.5 to 24.6 minutes for a full run (runs of 2026-12-18)
  - shell lines: all *.sh files in the repo, 446 to 110; Rust lines (backend and tests, tests included) 47,666 to 78,929
  - sweeps: #242 -53, #243 -43, #244 -1, #245 -274, #246 -12 lines net, 383 together
  - no Budget section this week: I don't know if the 100 € subscription held. Add one line if it did
  - the Allure screenshot shows suite names and counts only, no test names
---

Week two of the [vacation experiment](/blog/2026-12-07-appbahn-experiment) is done. Quick reminder: I want to check if one person with AI can build a complex system with the quality I would accept at work. The system is [AppBahn](https://appbahn.cloud), my own little Railway for the homelab.

[Last Friday](/blog/2026-12-11-appbahn-week-1) the bottleneck was me. This week the pipeline took my place 😅

## What got done

- 114 merged pull requests since the last post, 226 in total;
- milestone two is [released](https://github.com/DiverOfDark/AppBahn/releases/latest): you give a `WebApp` a Git URL and the name of a database. AppBahn builds the code with [GitImage](/blog/2026-11-22-gitimage), runs it at its own HTTPS URL with the database's credentials, and rolls out every push;
- the catalog grew from one template to ten: Postgres, a cache on Valkey, RabbitMQ, Kafka with its topics, three kinds of buckets, volumes and the web app;
- Postgres backs up to a bucket and restores from it, and a resource can be shared between namespaces;
- the queue is empty. Last Friday eleven pull requests waited for me, and as I write this there are zero open.

![The AppBahn UI: the shop web app is Ready, uses the Postgres shop-db, and lists its build job, Deployment and Service](/img/blog/appbahn-week-2-1.jpg)

The demos are on the project site, in [From a Git URL to an app with its database](https://appbahn.cloud/blog/from-a-git-url-to-an-app-with-its-database/). As before, the end-to-end tests record them by themselves.

And the tests. Since the last post:

- Rust tests went from 460 to 687;
- end-to-end tests from 133 to 236;
- acceptance criteria proven by a test from 116 to 178, covering 92 requirements of about 260. Last week it was 61.

Every pull request now runs about 1,100 tests and checks.

## Where the week went

23 of those 114 pull requests have "feat" in the title. And four of the 23 are features of the pipeline 😅 The other 91 are fixes, tests, refactoring and CI.

Last week I wrote that with AI, CI is the real reviewer. This week I paid the bill for that sentence.

**The cluster under the tests.** The end-to-end tests run against a real k3s with a dozen operators. Every run installed all of it from nothing, and that took 3 minutes 50 seconds before the first test started. Now the cluster is a QEMU virtual machine, saved once with its memory and restored for every run. It is ready in about five seconds.

**A report I can look at.** I wanted a nice UI to see what was tested. Now every CI run publishes an Allure report: one HTML page with every test, grouped by the requirement it proves, and a video of every page a browser test opened. I can't read all the code, but I can watch what the tests clicked.

![The Allure report of one CI run: 1115 results in six suites, 100% passed](/img/blog/appbahn-week-2-2.jpg)

**The cache.** The Nix cache moved from an S3 bucket to [Attic](https://github.com/zhaofengli/attic) in my homelab. Attic cleans up after itself: what nobody pulled for seven days gets collected.

Now the sad part. I wanted the whole end-to-end suite to pass in under five minutes. In CI that step takes about 13 minutes now. A week ago it took 10 😅 The setup is gone, but the number of tests almost doubled, and their times add up to 46 minutes while CI runs four of them at a time. So the next speedup has to come from the tests themselves.

The good part: when the inputs of a test did not change, its result is reused, and then the whole check takes 4 to 5 minutes. A full run takes 18 to 25.

## A flaky test is a bug

There is a rule in the repo: a test that fails and then passes on the same code gets a pull request that fixes the cause. No retries, no longer timeouts. This week the rule found three nice ones.

The Postgres operator sometimes restarted in the middle of a run. My first suspect was the fresh VM snapshot. The real cause sat in CloudNativePG's own manifest: a CPU limit of a tenth of a core. When many tests create a database at once, the operator gets throttled for seconds, misses its liveness probe three times, and the kubelet restarts it.

A sharing test failed once in a while, and the bug was in my controller. A claim deleted while its resource was going away was never released. A real bug in the product, found by a test I could have just restarted.

And the sample app the tests deploy ignored SIGTERM, so every rollout politely waited the full 30 seconds before killing it. In every test that rolled it out.

## Keeping it simple, week two

Last week I complained that the pipeline is a mix of Nix, cargo, custom Rust tools and pnpm, and that I get lost in it. This week it lost some parts:

- shell scripts went from 446 lines to 110, the pipeline's tests are plain Rust tests now;
- the end-to-end tests talk to the cluster through a Kubernetes client, where they used to start `kubectl` as a child process;
- fixed sleeps in the tests became watches. 23 three-second naps are gone.

The other direction looks less nice. The Rust code, tests included, grew from 48 to 79 thousand lines in one week. On Wednesday five sweep agents went through the repo, one per area, to remove dead and duplicated code. Together they removed 383 lines. The backend one found twelve 😅 Either the code is already tidy, or my sweep is too polite. I don't know yet.

## Two small things

Stacked pull requests hurt last week: a fix at the bottom meant a rerun of everything above it. Now CI skips a pull request that is stacked on another one, and starts when the one below it merges.

And one fun bug. Renovate should refresh the Nix lock file every Monday between midnight and 7 in the morning. GitHub started the scheduled run late on every Monday: at 14:19, at 14:06, at 19:57. So the window never matched, and the lock file stayed frozen since November 29. Nobody noticed, me included.

## What is next

The UI. In the plan it is milestone five, and I am moving it up: one week only on making the UI nice to use. The target: you create a Postgres from a form and copy its connection string, with zero lines of YAML. Versioning and releases, milestones three and four, come after that.

The plan itself grew from eleven milestones to fourteen this week: more depth for the catalog, an `appbahn connect` command that opens your database locally, and docs split by audience. It grows faster than I close it 😅

And I want AppBahn on my homelab as fast as possible, to start eating my own dog food. I expect it to hurt 😅

The finish line is still December 31: one of my real apps on the homelab, on a Postgres from an AppBahn template, installed from a public release.

What should I build next?
