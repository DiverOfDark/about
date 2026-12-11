---
title: "I switched to fibre, and my homelab noticed"
date: 2026-12-14
status: scheduled
summary: "Cable out, Telekom fibre in. The Speedport 7 broke my DHCP, my DNS and Tailscale on the same day, and got a Rust exporter of its own by the evening."
sources: homelab PRs #1921 and #1922 (merged 2026-12-09); DiverOfDark/speedport-exporter README; Prometheus (speedport_* now, fritz_* on 2026-12-09 before the switch); status.kirillorlov.pro (2026-12-11)
verify-before-publishing:
  - upload speed before and after (cable vs fibre plan): not in the sources, fill in or keep it without numbers
  - "a MikroTik hAP be³ is on its way": the model from the router research session; check it is the one you ordered
  - "the IPv6 DNS problem stays until the new router": the Pi-hole RA fix is from the session; check what still leaks
---

Last week my internet moved from a coaxial cable to fibre. The old FritzBox 6660 Cable went into a box, and a Telekom Speedport 7 took its place. Finally a proper fibre connection 😅

The best part is the upload. My backups leave the house every night, and on cable they crawled. Now they upload at real speed.

Of course, my homelab noticed the new router before I did.

## Same day, three problems

**DHCP stopped working.** With the new router I moved DHCP to Pi-hole, which runs on an old PC called alfheimr. Pi-hole was happily listening, but nobody got an address. The firewall on that box drops everything that isn't explicitly allowed, and DHCP's ports (UDP 67 and 547) were never on the list. Two numbers in the config, and leases came back.

**Tailscale went offline and stayed there.** During the switch the internet was unstable for about two hours. When it came back, everything looked fine: Tailscale said it was running, my headscale server said the node was connected. But the node never got its network map, and it stayed offline until I restarted it by hand. So now there is a small [watchdog](https://github.com/DiverOfDark/homelab/pull/1921): if a node is stuck like that for 5 minutes, it restarts Tailscale, and then waits at least 15 minutes before trying again, so a real headscale outage doesn't turn into a restart loop.

**My DNS split in half.** The Speedport announces itself as the DNS server for IPv6. So some requests from my devices went to the Speedport and some to Pi-hole: my local names didn't resolve, and ads sneaked past the blocker. Now Pi-hole announces itself over IPv6 too, but the Speedport keeps doing it as well. The real fix is a router of my own behind it, so a MikroTik hAP be³ is on its way. Until it arrives, IPv6 DNS stays a bit messy.

## A Rust exporter in one evening

My [status page](/blog/2026-11-17-hugin) had a FritzBox card, and Prometheus scraped the FritzBox for metrics. The Speedport speaks a completely different language, so both went red.

It turned out the Speedport 7 has a read-only JSON API that needs no login: its own web UI uses it to show the status page before you sign in. Four endpoints: router status, the fibre link, device info and the phone lines.

So I asked Claude to write an exporter for it, in Rust, as its own repo: [speedport-exporter](https://github.com/DiverOfDark/speedport-exporter). It exports 24 metrics: whether the internet is up, the optical power on the fibre, the line rate, the uptime. Serial numbers, MAC addresses, public IPs and phone numbers never leave the router.

It comes with a Helm chart: a ServiceMonitor, a Grafana dashboard and alerts. Internet down, and the optical signal getting too weak (warning at -27 dBm, critical at -28 dBm, which is the limit for this kind of GPON receiver). The image is 29 MB, and [GitImage](/blog/2026-11-22-gitimage) builds it right in the cluster from [one file in my homelab repo](https://github.com/DiverOfDark/homelab/blob/master/k3s-apps/speedport-exporter.yaml).

On the status page, the FritzBox card became a Speedport card. Hugin's model writes the widgets by itself, so the whole change was a new hint: which API to read, and what never to show.

![The status page: the Speedport card (internet up, optical RX -26.58 dBm, line rate 311/156 MB/s, uptime 1d23h), and the Pi-hole card below it](/img/blog/speedport-1.jpg)

And the first thing the new card told me: my fibre signal is -26.58 dBm, just half a dB above the warning I had set 😅 Let's see if the alert ever fires.

The exporter is public: [github.com/DiverOfDark/speedport-exporter](https://github.com/DiverOfDark/speedport-exporter). If you have a Speedport 7 at home, give it a try and tell me if it works on yours.
