Announcements for "I switched to fibre, and my homelab noticed".

## telegram
[Новый пост в блоге](https://kirillorlov.pro/blog/2026-12-14-speedport) (на английском) 🛜

Переехал с кабеля на оптику от Телекома. Наконец-то нормальный аплоад, бэкапы теперь заливаются с человеческой скоростью.

Хоумлаб новый роутер заметил раньше меня 😅 В первый же день отвалился DHCP, Tailscale ушёл в офлайн и сам не вернулся, а часть DNS-запросов по IPv6 пошла мимо Pi-hole. Первые два починил, для третьего уже едет микротик.

Зато у Speedport 7 нашёлся JSON API со статусом, даже логин не нужен. Клод за вечер написал под него [экспортер на Rust](https://github.com/DiverOfDark/speedport-exporter), и теперь в графане видно сигнал в оптике, а если интернет упадёт, прилетит алерт.

А у вас за провайдерским роутером стоит свой? Или живёте на том, что выдали?

## linkedin
Last week my home internet moved from coaxial cable to Telekom fibre. Finally a decent upload: my backups leave the house at real speed now.

My homelab noticed the new router before I did. On day one DHCP stopped working, Tailscale went offline and didn't come back by itself, and some of my DNS requests started skipping Pi-hole over IPv6. I fixed the first two the same day. For the third one, a router of my own is already on its way.

The nice surprise: the Speedport 7 has a read-only JSON status API that needs no login. Claude wrote a Prometheus exporter for it in Rust in one evening. Now I see the optical signal in Grafana and get an alert when the internet goes down.

More details on my website: https://kirillorlov.pro/blog/2026-12-14-speedport
Code: https://github.com/DiverOfDark/speedport-exporter

What sits behind your ISP's router at home? Or do you run on the box they gave you?
