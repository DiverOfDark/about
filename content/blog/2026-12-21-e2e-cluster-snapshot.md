---
title: "My end-to-end tests get a whole Kubernetes cluster in five seconds"
date: 2026-12-21
status: scheduled
summary: "Every test run of AppBahn installed k3s and a dozen operators from nothing: almost four minutes. Now the cluster is a QEMU VM saved with its memory, and a run restores it in about five seconds. With the list of things that bit me on the way."
sources: appbahn-dev docs/adr/0017-e2e-cluster-from-a-vm-snapshot.md, pull requests #177, #206, #213, #216, #263 and nix/operators.nix (checked 2026-12-18); homelab PR #1957; the Allure report of CI run 50327587226
verify-before-publishing:
  - the tests and the harness are not in the public repo; check you are fine with this level of detail about them
  - "3 minutes 50 seconds of a 12-minute step", idle cores, the options and all restore timings: ADR 0017, measured 2026-12-13 and 12-14
  - the ADR says "laptops"; I wrote "my desktop" for the Ryzen 9 7950X. The Intel machine (i5-12400) is asgard; I call it "the Intel node of my homelab"
  - "about a dozen operators": 12 entries in nix/operators.nix (PR #177 says 14)
  - snapshot build: 383 s (#206) and 526 s (#213), so "6 to 9 minutes"
  - Attic story (3 GiB snapshot, 6 GiB in memory, exit 137, 256 MiB parts): the description of #177
  - "/dev/kvm from KubeVirt's device plugin": ADR 0017 and homelab #1957
  - CI numbers: the end-to-end step took 592 s on 2026-12-13 (177 tests) and 762 to 989 s on 2026-12-18 (236 tests); the timeline shows 226 tests of the main pass over about 9 minutes
  - the link to the week-two post works only if that post is published first
  - the timeline screenshot shows lanes and durations only, no test names
---

For [AppBahn](https://appbahn.cloud), my own little Railway for the homelab, the end-to-end tests run against a real Kubernetes. It is a k3s with about a dozen operators: CloudNativePG for Postgres, Strimzi for Kafka, cert-manager, the RabbitMQ and Valkey operators and so on. I like it that way. A test applies a small YAML and checks that a real database answers.

What I did not like: every run built that cluster from nothing. k3s in a Docker container, then every operator, one after another, each waited on until it is ready. In CI that took 3 minutes 50 seconds of a 12-minute step.

And in this project [the code is written by AI agents](/blog/2026-12-07-appbahn-experiment). An agent changes one test, runs it, and pays those four minutes. On every iteration 😅

## Four minutes of waiting

My first thought was to give it more CPU. Then I looked at the node during the setup: 3 to 7 of its 12 cores were idle. The setup waits. For CRDs, for webhooks, for the readiness probe of every operator.

So I went through the options:

- install all operators at once: about 70 seconds. Better, and still a minute on every run;
- run the tests on my homelab cluster, or in a vcluster inside it: the tests work as cluster admin, some of them need an empty cluster, and two runs at once would step on each other;
- a Docker checkpoint with CRIU: inside CI's Docker-in-Docker it could not checkpoint even a busybox container;
- a warm disk, saved after the setup: the VM boots with everything installed, but every pod starts again and waits for its probes. 45 to 70 seconds.

The last one gave me the idea. The disk remembers what is installed. The memory remembers that it is running. So let's save both.

## Save the memory too

A QEMU virtual machine can be saved together with its memory, like a laptop that goes to sleep. So the cluster became a NixOS VM with k3s inside. It boots once, everything in it becomes ready, and then it gets saved.

Every test run restores its own copy:

- the disk is a copy-on-write layer on top of the saved one: 0.07 seconds;
- the memory, about 6 GB, loads through QEMU's [mapped-ram](https://www.qemu.org/docs/master/devel/migration/mapped-ram.html) in 3.8 seconds. As one plain stream it took 23;
- about a second after the VM resumes, the API server answers, and the operators' webhooks answer right away.

No pod restarts. For the cluster nothing happened, it just blinked.

After that the run adds what changes with the code: the images built from the current commit and the Helm chart. That is 10 to 15 seconds more.

Building the snapshot takes 6 to 9 minutes. It happens when an operator's version changes, and then everybody else gets it from the cache. Everything that never changes between runs is baked into the VM's image by Nix: the operators' manifests sit in k3s's [auto-deploy folder](https://docs.k3s.io/installation/packaged-components), their images are archives that k3s imports before the kubelet starts, and the OIDC provider runs as a plain service. Building the snapshot comes down to boot, wait, save. It needs no registry at all.

One more trick so it all fits into 8 GiB: an admission policy inside the VM lowers what every pod requests to 64 MiB and a tenth of a core. The tests check behaviour, and no test cares how much a pod asked for.

## What bit me

### The CPU

A snapshot saved on my desktop, an AMD Ryzen, restored on the Intel node of my homelab and panicked on the first device it touched. The saved memory remembers which CPU it saw: the Ryzen has 48 physical address bits, the Intel one has 39.

Now every VM gets the same modest CPU, `-cpu Haswell-v4,phys-bits=39`. The same snapshot restores on the Intel node in a second.

### The clock

A restored VM wakes up in the past, at the moment it was saved. The obvious fix is to set its clock to the host's time right after the restore.

I tried. The operators saw time jump, their leaders lost their leases, and they restarted, Strimzi and cert-manager among them. So much for "nothing happened".

So the guest keeps its own time: the moment it was saved, plus how long it has run since. Nothing compares it with the host's clock, because every token and certificate is issued and checked inside the VM.

It has one funny consequence. Certificates issued inside are valid for 90 days of guest time. With a very old snapshot they would look expired from outside. So a snapshot lives four weeks, and then it is built again.

### KVM in CI

My CI runners are pods in the homelab cluster, Talos on bare metal. A VM there needs `/dev/kvm` inside the runner's container. KubeVirt's device plugin hands it out, and the whole change is [six lines](https://github.com/DiverOfDark/homelab/pull/1957).

### The cache ate the runner

The packed snapshot is about 3 GiB, and it lives in my Nix cache, [Attic](https://github.com/zhaofengli/attic). Attic holds a whole file in memory while it pushes it, and its watcher pushed the same file a second time. That is 6 GiB next to a running 8 GiB VM, and the runner got OOM-killed.

Now big files go into the cache in parts of 256 MiB, and Attic needs about 0.3 GiB.

### Two VMs are one too many

One VM takes 8 GiB and all the cores it can get. A second one beside it made the host take memory away from the first, until its virtual CPUs stalled. So there is a lock: one run's VMs per machine at a time, and the next run waits.

### traefik.yaml

k3s skips any manifest in its auto-deploy folder that is named after a component you disabled. I disable the built-in Traefik and install my own, from a file called `traefik.yaml`. It was ignored without a single word in the logs 😅 The files are called `e2e-<name>.yaml` now.

### And once the snapshot was innocent

After the switch the Postgres operator sometimes restarted in the middle of a run. Of course I blamed the snapshot and its clock. It turned out to be a CPU limit in CloudNativePG's own manifest. That story is in the [week two update](/blog/2026-12-18-appbahn-week-2).

## The numbers

- a cluster with every operator, per run: 3 minutes 50 seconds before, about 5 seconds now, plus 10 to 15 for the run's images and the chart;
- building the snapshot: 6 to 9 minutes, once per operator change or every four weeks;
- the VM: 8 GiB of memory and 12 virtual CPUs.

And the honest part. The whole end-to-end step in CI did not get shorter. In the same week the number of tests almost doubled, to 236, so the step went from 10 minutes to about 13. The cluster stopped being the slow part, and now the tests are.

![The timeline of one CI run from the Allure report: 226 end-to-end tests in four lanes, about nine minutes](/img/blog/e2e-cluster-snapshot-1.jpg)

For me the bigger win is the local loop. An agent runs one test with a filter and gets a fresh, complete cluster in seconds. It is the same cluster CI uses, with nothing left over from the run before.

The price: the end-to-end tests now need Linux with KVM, and a new operator version means a new snapshot.

AppBahn's code is on [GitHub](https://github.com/DiverOfDark/AppBahn). The tests and this harness are not public yet, so this time there is no file to link. If you want the details, ask me.

How do you bring up a cluster for your end-to-end tests? I would love to hear it.
