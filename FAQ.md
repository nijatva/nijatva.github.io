# Frequently asked questions

**Is it free?**
Yes. There is no paid tier, no account, and nothing to buy inside an app.

**Do I need root or a custom ROM?**
No. Every app is a normal Android app. You install it, and it works on a stock phone.

**Why are there no screenshots of a "Nijatva OS"?**
Because there is no Nijatva OS. There is a suite of apps, a launcher, and a set of shared
design rules. The phone underneath is still Android, made by your manufacturer.

**How many apps are there?**
28 pages on this site. Some are mature, some are early. Each app page says which.

**Where do I download them?**
From each app's GitHub Releases page. There is no store to install first — the
[Appstore](apps/appstore.html) exists, but it is optional.

**Do the apps talk to each other?**
Yes, through a local hub: a ContentProvider guarded by a signature permission, with a local
search index. No server, no network, no port. If the hub is not installed, each app falls back
and keeps working.

**Why is Play Services allowed now?**
The old rule banned it everywhere and was enforced by a Gradle plugin that lived in its own
repository. That repository was deleted and took every build with it. Play Services is now
allowed where a feature has no offline equivalent — and the app has to say so in its README.
Ads, analytics and crash-reporting SDKs are still banned, in every app, with no exception.

**Which apps need the internet?**
The browser, the RSS reader and the store. Each one declares it, and each one works offline
for everything else.

**Can I contribute?**
Read [CONTRIBUTING.md](https://github.com/nijatva/.github/blob/main/CONTRIBUTING.md). The most
useful thing you can send is a privacy claim that turns out to be false.

**Is there a roadmap?**
Yes, in [nijatva-suite](https://github.com/nijatva/nijatva-suite) — and it is a list of what is
missing, not a promise of dates.
