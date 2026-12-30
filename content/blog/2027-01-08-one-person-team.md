---
title: "One person can do a team's work now. Who carries the team's responsibility?"
date: 2027-01-08
status: scheduled
summary: "With agents I shipped a team's amount of code alone. The knowledge of that code is not the problem. Decisions, accountability and trust still sit in one head, and I think this is why enterprises don't see a 10x speedup. I have no answer, so I am asking."
sources: appbahn-dev master at 4846035 (2026-12-30), AGENTS.md, docs/process/ai-development.md (AI-2, AI-5, AI-6), docs/adr, the CI report comment on #376, reviews on #376 and #384; the week-one and results posts; arXiv 2607.01418 (Murphy-Hill, Butler, Savelieva, Microsoft, 2026-07-01); arXiv 2607.01904 (He et al., "AI Writes Faster Than Humans Can Review", v4 of 2026-12-01); Faros AI "The Speed Trap: 8 takeaways" (2026-09-18); abstracts and the Faros page read on 2026-12-30
verify-before-publishing:
  - THE OPINION IS YOURS. The split into knowledge, decisions, accountability and trust is my proposal from the chat of 2026-12-30; you picked the open ending
  - nothing here names your employer; "every company" and "enterprises" are general. Read it once with that in mind anyway
  - "342 merged pull requests in 25 days, about 14 a day": appbahn-dev master from 2575e96 (Dec 5) to 4846035 (Dec 30)
  - "every agent session starts as a new hire": AI-2 says one slice is one pull request and one agent session; sessions start from AGENTS.md, docs/spec, docs/slices and docs/adr. "Nobody has tried it with a second person" is my assumption, correct it if somebody has
  - "eleven pull requests waited for me": the week-one post
  - "I approve the acceptance criteria": AI-6 now says you approve them by merging the pull request that ships the slice. The first post and the results post say "before any code gets written". Check which one is true today
  - "a second AI from another company reviews every pull request": chatgpt-codex-connector reviewed #376 and #384; I checked only these two
  - "434 criteria have a passing test": the CI report on #376
  - "No second human has ever checked": my assumption
  - outside numbers are all from 2026 (you called the 2025 DORA report outdated on 2026-12-30). I read the two arXiv abstract pages and the Faros page, not the full papers
  - Microsoft: "tens of thousands of engineers", "roughly 24% more pull requests than they would have otherwise", a four-month window; observational
  - the 802-developer study: 196,212 pull requests, Jan 2024 to Apr 2026, an unnamed "mid-sized, AI-forward software company"; "about 12%", "only in the tenth month", "load per reviewer doubled" are from the abstract. "a 2x target" is my reading of the title ("an Enterprise 2x Mandate"): check in the paper what exactly had to double. Observational, and the authors call pull requests "only a proxy for productivity"
  - Faros: pull requests merged with no review up 76.3%, monthly incidents up 125.4%. It is telemetry from a vendor that sells engineering analytics, and the page does not say what the baseline is
  - the three ideas in "What I don't know" are mine, written as open options. Cut the list if you want the ending fully open
  - "That is the bet I made in the first post": "My bet is that the same guardrails work for AI agents"
  - no image in this post, so Telegram sends the text with a preview card
---

In the [results of my vacation experiment](/blog/2026-12-31-appbahn-results) I left one question open. Here is the long version of it. Spoiler: I still have no answer 😅

## One person, the output of a team

Quick reminder. For three and a half weeks I built [AppBahn](https://appbahn.cloud), my own little Railway for the homelab, and AI wrote all the code. 342 merged pull requests in 25 days, about 14 a day. 120 thousand lines of Rust, and most of them I have never read.

A few years ago this amount of work meant a team. And every company tries hard to avoid depending on a single person. That is what code review is for, and the bus factor, and the colleagues who cover for you while you are on vacation.

So here I am, a team of one with a bus factor of one. I wanted to understand what exactly depends on me.

## The part that is already solved

My first thought was knowledge: nobody else knows this code. Then I noticed that I don't know it either 😅 And the project still moves.

The reason is simple. Every agent session starts as a new hire with zero memory. It knows nothing about AppBahn. It reads the rules in `AGENTS.md`, the spec with its numbered requirements, the slice with its acceptance criteria, the decision records, and then it ships a change. That happens about 14 times a day. If the docs were bad, my new hires would fail 14 times a day.

So the knowledge of the code sits in the repo, in the specs, the criteria and the tests. A second person with an agent could read the same files. Nobody has tried it yet, so take it as a guess.

## Three things that still sit in my head

**Decisions.** In week one the agents implemented a whole milestone in one day. Then eleven pull requests waited for me for the rest of the week. Each of them turned into a product question: who maintains the template catalog, do we need this option at all. The agents could not answer those for me.

**Accountability.** When crier stops sending me the news digest, there is exactly one person to blame. In a homelab that is fine: when it breaks, I fix it. In a company somebody has to sign that this goes to production, and somebody gets the call at night.

**Trust.** I approve the acceptance criteria. An agent writes the tests, a second AI from another company reviews every pull request, and a table in CI says that 434 criteria have a passing test. I trust that table. No second human has ever checked that the tests prove what the criteria say. Companies call this the four-eyes principle. My setup has two eyes and a lot of machines 😅

## Fast because alone

Here is the uncomfortable part. All three sat with one person, so each of them took minutes. A product question got its answer as soon as I read it. Nobody had to agree with me.

Now imagine the same 14 pull requests a day, and each of them waits for a second person to approve it. Or every product question waits for a meeting. I was already the bottleneck in week one, and that was me alone.

Shared responsibility makes a project safe. One person who decides everything makes it fast. I got the speed because I took all the responsibility. And I could take it because the worst case is my own homelab being down.

## Maybe this is why there is no 10x

I think this is also a hint why we haven't seen a 10x speedup from AI in enterprises. Agents write the code much faster. Decisions, accountability and trust are still shared between the same people, and people answer at the speed of people.

The numbers from this year point the same way:

- [Microsoft measured](https://arxiv.org/abs/2607.01418) its own rollout of coding agents in early 2026, across tens of thousands of engineers. Those who adopted them merged roughly 24% more pull requests;
- a [study of one company](https://arxiv.org/abs/2607.01904) with 802 developers and a 2x target found about 12% more pull requests once a developer started using AI. The target was reached only in the tenth month, and the load per reviewer doubled;
- [Faros AI](https://www.faros.ai/blog/ai-speed-trap-takeaways) looks at the telemetry of 22,000 developers and reports 76% more pull requests merged with no review at all, and 125% more incidents per month.

24% and 12% are good numbers, and they are very far from 10x. More code arrives, and the queue in front of the humans grows.

## What I don't know

A few ideas I keep coming back to:

- a second person reviews the specs and the criteria, and nobody reviews the code. Then it is a team again, and it moves at the speed of people;
- the responsibility moves into the pipeline: the checks decide, and people write the rules for the checks. That is the bet I made in the first post. It covers trust much better than it covers decisions;
- every small system gets one owner, and the company accepts a bus factor of one for it.

I don't know which of these works, or if any of them does.

How would you solve this? One person moves fast, shared responsibility keeps things safe, and I want both. I would love to hear your opinion.
