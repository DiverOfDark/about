Announcements for "My end-to-end tests get a whole Kubernetes cluster in five seconds".

## telegram
[Новый пост в блоге](https://kirillorlov.pro/blog/2026-12-21-e2e-cluster-snapshot) (на английском) 📸

В [AppBahn](https://appbahn.cloud) я гоняю e2e тесты на живом k3s с дюжиной операторов. Раньше кластер на каждый прогон поднимался с нуля, а это почти четыре минуты. А агент чинит тест так: поправил, запустил, четыре минуты подождал. И так по кругу 😅

Сейчас кластер живёт в виртуалке. Снапшот с неё снимается один раз, вместе с памятью, а каждый прогон просто поднимает свою копию. Пять секунд — и кластер готов, ни один под даже не рестартится.

По дороге собрал все грабли. Снапшот, снятый на Ryzen, на Intel падал в kernel panic. А стоило после восстановления поправить в виртуалке время, как все операторы дружно ушли в рестарт. В итоге время в виртуалке я больше не трогаю, пусть живёт в прошлом 🙈

А вы как поднимаете кластер для e2e тестов? kind, общий стенд или что-то своё?

## linkedin
The end-to-end tests of AppBahn run against a real k3s with about a dozen operators. Every run used to build that cluster from nothing, which took almost four minutes. With AI agents writing the code it hurts twice: an agent changes one test, runs it, and waits four minutes on every iteration.

Now the cluster lives in a QEMU VM that was saved once together with its memory. Every run restores its own copy and has a complete cluster in about five seconds. No pod even restarts.

A few things surprised me on the way. A snapshot saved on an AMD Ryzen panicked on an Intel machine. And when I set the clock after a restore, the operators lost their leader leases and restarted, so the VM now keeps living in its own past.

More details on my website: https://kirillorlov.pro/blog/2026-12-21-e2e-cluster-snapshot

How do you bring up a cluster for your end-to-end tests: kind, a shared environment, or something of your own?
