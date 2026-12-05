---
title: "AppBahn: my vacation experiment with AI"
date: 2026-12-07
status: scheduled
summary: "Can one person with AI build a complex system at the quality I would accept at work? I have three weeks of vacation to find out, and I am doing it in public."
sources: repos DiverOfDark/appbahn-dev and AppBahn (checked 2026-12-05); appbahn-dev docs/process/ai-development.md, docs/milestones.md, AGENTS.md; Coolify issue #2390; Kubero README
verify-before-publishing:
  - "45 pull requests": merged on appbahn-dev master by 2026-12-05; recount on Sunday
  - "weekends plus one Friday evening": true for all appbahn-dev commits up to 2026-12-05 (Fri 2026-11-27 20:52–21:50 the only weekday); recheck if anything lands before Monday
  - "under two minutes": the AI-4 target for nix run .#check; is it true today?
---

From Monday I am on vacation until the end of the year. As is tradition, I am going to spend it on a side project 😅 But this time it is an experiment, and I will run it in public.

The claim I want to check: with AI, one person can build a complex system, with the quality I would accept at work. My earlier posts were about small tools for one person, like a task manager or a dashboard. AI made those cheap. Now I want to see if it scales up to something big.

## Why me

I have spent years on CI/CD and developer experience. Pipelines, checks, release processes, the stuff that keeps a team of humans from breaking things. So I know what "good quality" looks like and how to enforce it. My bet is that the same guardrails work for AI agents, maybe even better: an agent never gets tired of running the checks.

## What I am building

[AppBahn](https://appbahn.cloud) is my own little Railway for my homelab Kubernetes. You write one small object, like "Postgres, small, 10 GiB", and get a working database plus a Secret with its connection details. Templates wrap the operators I already run, such as CloudNativePG, live in Git, and come with a form in the web UI.

Right now a database for a new app means a CloudNativePG manifest, guessing at sensible defaults, and passing the password to the app by hand. Every new app, the same routine.

I looked at the existing tools first. Coolify is built around Docker and SSH, and its maintainers [closed the Kubernetes request](https://github.com/coollabsio/coolify/issues/2390). Kubero runs on Kubernetes, but its add-ons live inside Kubero apps and its UI. I want small YAML files in Git, which my cluster is already built from.

![The AppBahn website: "A Kubernetes operator that turns a reusable template into a running backing service"](/img/blog/appbahn-experiment-1.jpg)

## Process first

I started on Sunday, November 22, and the first thing I built was the process. Every piece of work is a small slice with acceptance criteria, and I approve them before any code gets written. Each criterion becomes a test with the same id, and one command shows which requirements are proven by which tests. One more command runs every lint, build and test, and the linters allow zero warnings. The agent has to pass it before it opens a pull request.

All the prep so far happened on weekends, plus one Friday evening after work. My day job comes first, so this is all the time it got. In that time: 45 merged pull requests and two public releases, with the backend in Rust and the UI in Svelte. The groundwork is done: the binary, the web app's shell, the design system, the site, the release pipeline. As of today it can't deploy anything yet 😅

## The rules

- I write the specs and review the pull requests, the AI writes all the code;
- the AI is my regular $100 Claude subscription, nothing extra on top;
- I review what a change does and why; code that touches secrets, permissions or CI I read line by line;
- every Friday a short update in [my Telegram channel](https://t.me/diverofdark_public): what got merged and how often the checks caught something;
- at the end, one post here with the results, good or bad.

The finish line for December 31: one of my real apps on the homelab runs on a Postgres created from an AppBahn template, installed from a public release. If it's there, the experiment worked. If it isn't, I will write about what broke.

The code is published with every release: [github.com/DiverOfDark/AppBahn](https://github.com/DiverOfDark/AppBahn). If you have tried to build something big alone with AI, I would be glad to hear where it went wrong for you.
