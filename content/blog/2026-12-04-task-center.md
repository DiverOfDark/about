---
title: "Task Center: Windows' Task Manager for my Linux desktop, built on a Sunday morning"
date: 2026-12-04
status: scheduled
summary: "I wanted Windows' Task Manager on Linux, with drive health and the temperature of everything. The first version ran 40 minutes after I asked for it."
---

On Sunday morning I wanted a task manager. Mission Center is installed on my machine, and in general it is a good app. But it sometimes struggled and froze, and it showed every virtual network Docker had made, so the network part was one long list of bridges. Not polished in exactly the places I cared about.

What I really had in mind was Windows' Task Manager: the same layout, a graph for every device, and a few things for my own desktop, like the health of my drives.

So I asked [Craft Anything](https://github.com/storytold/craft-anything) to build one. It is a tool that studies how an existing app works and then builds your own version of it.

I wrote the request at 9:38. At 10:19 I was already running the first version, and before one o'clock it had a [GitHub repo](https://github.com/DiverOfDark/task-center), eight releases, self-updates and a [docs site](https://diverofdark.github.io/task-center/) 😅

![Task Center, CPU page: a graph for each of 32 logical processors of a Ryzen 9 7950X, with speed, temperature and caches on the right, and every device in the sidebar](/img/blog/task-center-1.jpg)

## How it went

First Craft Anything read the Mission Center Flatpak on my machine and asked: fork it, or write a new one from scratch? From scratch. My list was CPU, memory, processes, GPU, SMART data and free disk space, and the target was Windows' Task Manager.

The fun part: at the start I could not figure out how to point it at a Flatpak app, so I just gave it the URL missioncenter.io as the target. Craft Anything took that literally. After every change its checker looked for a built website and complained: "No built site found". 19 times in one hour. Each time the builder patiently explained that this is a desktop app. In the end I just said that I don't need the website yet, I want to run the app.

Then I clicked around and asked for things:

- smooth scrolling graphs, they were jumping;
- proper mouse cursors, and labels that you can't select by accident;
- partitions of every disk with free space, and disk temperature;
- zram details for memory;
- Flatpaks, AppImages and Docker/Podman containers as groups in the app tree.

After that I moved to a normal Claude Code session to make it a real project: a repo with only the sources, an AppImage pipeline, updates from GitHub releases, and stopping containers that belong to another user. When something needs root, it asks for your password and shows the exact command first.

And the wishes kept coming. Which memory module sits in which slot, with its speed in MT/s and its temperature, like on Windows. How hard every fan is working, in percent next to the RPM. Each of them was a new release a few minutes later.

## What it shows

- **Performance:** CPU (overall or each logical processor), memory with zram and swap, every disk, every real network card (no Docker bridges), graphics cards, fans and the laptop battery;
- **Apps:** desktop apps with their icons, Flatpaks, AppImages, containers and the whole process tree, with CPU, memory, disk and GPU use;
- **Services:** systemd services. Start, stop, restart, and read the recent log.

The drive health card is my favourite. SMART comes from UDisks, so it needs no password and never wakes up a sleeping hard disk.

![Task Center, disk page for a WD_BLACK SN770: a green "Drive health: Healthy" card with 1.1 years powered on, 7% of rated life used and 0 media errors, graphs, and three partitions, the biggest 94% used](/img/blog/task-center-2.jpg)

And the first thing it showed me: my NVMe is 94% full again. The week before I freed about 200 GB on it 😅

## Why build it

There are many task managers for Linux, and they are fine. None of them was exactly mine: the layout I'm used to from Windows, my memory slots, my fans and my drives in one window. Nobody would write a whole task manager for one desktop, it was never worth the time. Now it is one Sunday morning.

## What is inside

- Rust and egui, about 7,400 lines, one AppImage for x86_64 and ARM;
- it reads `/proc` and `/sys` directly, every ½ to 4 seconds, and can pause;
- it updates itself from GitHub releases;
- Renovate keeps it up to date, with the same shared config as my other repos;
- docs on mdBook, in the same style as my other projects.

If you try it on your machine, tell me what is missing or what breaks.

[github.com/DiverOfDark/task-center](https://github.com/DiverOfDark/task-center)
