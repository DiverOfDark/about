---
title: "A two-second test on an overloaded runner made my UI fast"
date: 2027-01-04
status: scheduled
summary: "AppBahn's spec says a canvas of 50 nodes shows within 2 seconds. The test for it kept failing on a CI runner with a load of 155. I kept the limit, and the search for the lost time went through the browser, the backend and the controller."
sources: appbahn-dev docs/spec/ui.md (UI-8), pull requests #380, #381, #384, #385 (merged 2026-12-27) and #420 (merged 2026-12-28), tests/e2e/README.md (all checked 2026-12-30)
verify-before-publishing:
  - the tests and the harness are not in the public repo; check you are fine with this level of detail about them
  - "On my desktop it passed": I infer it from the full local runs in #381 and #384 (382 of 382 pass unpinned). Check it matches what you saw
  - "They all share one server, an i5-12400": from your message of 2026-12-30 and homelab #2094 (the runners share asgard); its 12 threads match the "12 CPUs" of #380
  - "load average was 155 on 12 CPUs": the last line of the UI-8/a part of #380
  - "three more browser tests next to it": #420 ("three other browser tests and the cluster's reconciles")
  - round one: all figures from #380 (650 ms of main-thread work at 4x CPU throttling; palette about 85 ms; about 110 icons, about 60 ms; layout 40 to 55 ms; first paint 590-704 ms to 422-502 ms; 2441, 2288 and 2413 ms on 3 CPUs)
  - round two: #381 (137 reviews, 118 rounds to 2; payload about 6 ms in a debug build; review latency p50 96 ms, p90 1447 ms under the 3-CPU pin; "about 1 run in 3")
  - round three: #384 (10 of 10 at 247 to 1228 ms; before 494, 1157, 1503, 1606, 2772)
  - the controller: #385 (GET /apis about 1,600 to 2 per run, Secret LIST and WATCH about 650 to 4, slowest acceptance 9.02 s to 4.34 s; the 10 s failure was seen once in 10 runs)
  - the ending: #420 (2486 ms on #409, which removes unused exports; the test's name now ends in _alone)
  - "extremely responsive, to a level I didn't expect" are your words from chat (2026-12-30)
  - the screenshot is a frame of the recorded demo (site/public/demos/dev-and-prod.webm) with 5 nodes. A canvas with 50 nodes would fit this post better: a screenshot or a short video from you
---

[AppBahn](https://appbahn.cloud), my own little Railway for the homelab, has a canvas now. Every app, database and topic of a project is a node, and you wire them together with arrows. One line in the spec says how fast it has to be:

> The canvas renders a project of 50 nodes within 2 seconds.

![The AppBahn canvas: an app wired to two Kafka topics, a broker and a Postgres](/img/blog/two-second-canvas-1.jpg)

Of course there is a test for it. It creates ten apps with four resources each, opens the page in a real browser, and measures the time from the start of the navigation until all 50 nodes and 40 arrows are drawn. On my desktop it passed. In CI it failed.

## The runner

My CI runs on self-hosted runners in the homelab. They all share one server, an i5-12400, and it is busy. In the run that failed, the load average was 155 on 12 CPUs 😅 Three more browser tests were clicking around next to mine, and a k3s with a dozen operators was reconciling everything they created.

The easy fix was obvious: raise the limit to five seconds, or add a retry. I have a rule against that. A test that sometimes fails is a bug and gets a fix for its cause. So the limit stayed, and Claude went looking for the lost time.

To get CI's conditions on my desktop, the whole setup was pinned to three CPU cores: the VM with the cluster, the backend and every browser.

## Round one: the browser

A CPU profile of the page, with the CPU throttled four times, showed about 650 ms of work before the canvas appeared. Most of it had nothing to do with the canvas:

- the command palette was closed, and it still rendered every command it knows. The canvas registers one command per node. On every change of that list the palette scrolled its selected item into view, and the browser had to lay out the whole page for it;
- the New dialog, also closed, did the same for every template in the catalog;
- about 110 icons were assembled from their parts again and again, 60 ms together;
- the automatic layout ran again on every update, for the same graph;
- every update from the server rebuilt all 50 nodes and all 40 arrows.

One pull request fixed all five. Closed dialogs render nothing, an icon is built once, the layout is remembered while the graph keeps its shape, and an update redraws only the nodes it changed. The first paint went from 590–704 ms to 422–502 ms.

Then the test failed three times of three on those three CPU cores: 2441, 2288 and 2413 ms 😅

## Round two: the backend

The page was waiting for its data. Before the UI shows anything, the backend asks Kubernetes what this person is allowed to see: one `SubjectAccessReview` per template, per project, per instance. It asked them one at a time, and waited for each answer before the next question.

A new test counts this with a stand-in API server and 50 instances. 137 questions, asked in 118 rounds, one after another. On the squeezed cluster the API server answered half of them within 96 ms, and one in ten took 1.4 seconds or more. Now multiply that by 118.

Today the same 137 questions go out in 2 rounds. Building the whole answer for 50 instances takes about 6 ms, so the backend had only ever been waiting. And every message goes to the browser as soon as it is ready.

I like that test a lot. It counts rounds, so a busy machine can't make it fail.

The canvas still failed about one run in three.

## Round three: ask less

The last part was what the first message asks about. It asked if the person may list every kind in the cluster. That included dozens of kinds the other tests were creating at that very moment, and every new kind was a question nobody had asked before.

Now the first message asks only about the namespace on the screen. The complete answer follows a moment later, if it differs.

Ten runs of ten passed on three CPU cores, between 247 and 1228 ms. Before that change: 494, 1157, 1503, 1606 and a failed 2772.

## A bonus in the controller

While the cluster was squeezed like that, another test failed once: the controller needed more than ten seconds to accept a new template. Same method, another place.

It turned out that the controller asked the API server for the list of all API groups about 1,600 times per run, and opened about 650 lists and watches of Secrets. Now it is 2 and 4. The slowest acceptance went from 9 seconds to 4.3.

## The honest ending

The next day the test failed again, with 2486 ms, on a pull request that only removed unused exports 😅

On a runner that busy, two seconds are the page's time plus whatever its neighbours take. So the test now runs alone, after all the others. The limit and the measurement stayed the same.

So yes, in the end I did change the test. I changed it after it had found a closed dialog laying out the page, 118 round trips and 1,600 useless requests.

## What I took from it

A fast desktop hides all of this. Every one of these problems was there on my machine too, I just never had a reason to look. The overloaded runner made each of them big enough to see.

And the whole UI is extremely responsive now, to a level I didn't expect.

Do you run performance tests in CI, and how do you keep them honest on shared runners? I would love to hear it.
