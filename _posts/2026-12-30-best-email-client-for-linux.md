---
title: "Best Email Client for Linux (Dec 2026): 10 Picks Compared"
description: "The best email client for Linux in December 2026 is Thunderbird. Evolution, KMail, Geary, Claws Mail and aerc compared, with apt, dnf and Flatpak installs."
author: oceanofanything
date: 2026-12-30 09:00:00 +0530
categories: [tools, productivity]
tags: [email client, Linux, Ubuntu, Thunderbird, open-source, Flatpak, imap, email privacy, email security, productivity]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-30-best-email-client-for-linux-images@main/2026-12-30-best-email-client-for-linux.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-30-best-email-client-for-linux-images@main/thumb-800w.webp
  alt: "Best email client for Linux as a periodic table: ten clients as element tiles with their latest versions, Thunderbird 161.0 highlighted, next to Ubuntu, Debian, Fedora, Mint, Arch and Flathub marks"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
---
The best email client for Linux for most people in December 2026 is Thunderbird: it runs on every desktop, it's in every major distro's repositories, OpenPGP is built in, and the Release channel speaks Microsoft Graph for Microsoft 365 mail. On GNOME, Evolution is the better pick if you need Exchange or Microsoft 365 calendars and contacts. On KDE Plasma, use KMail. If you live in a terminal, use aerc.

I checked every version, package name and Flathub ID on December 8, 2026: Ubuntu's archive through Canonical's madison tool, Debian through sources.debian.org, Fedora through mdapi, Arch through archlinux.org, Flathub through its API, and GitHub, GNOME GitLab, KDE Invent and sourcehut for release data. I didn't install these clients for this post; every command below comes from the package registries and official docs linked next to it. If you want the Windows and macOS side, see my [best free email clients](/posts/best-free-email-clients/) roundup. More email guides live in the [email outreach hub](/email-outreach/).

## TL;DR

- Best overall: [Thunderbird](https://www.thunderbird.net/) 161.0 (November 24, 2026). On Flathub its ID is now `org.mozilla.thunderbird`, lowercase; the old `org.mozilla.Thunderbird` is marked end of life.
- Ubuntu's own pick: Ubuntu 26.04 LTS installs Thunderbird (as a snap) only if you choose "Extended selection" in the installer. "Default selection" ships no email client.
- GNOME and Microsoft 365: [Evolution](https://gitlab.gnome.org/GNOME/evolution) with its EWS package, which also contains a Microsoft 365 (Graph) backend.
- KDE Plasma: [KMail](https://apps.kde.org/kmail2/), part of Kontact, with OpenPGP, PGP/MIME and S/MIME on its feature list.
- Simple and pretty on GNOME: [Geary](https://gitlab.gnome.org/GNOME/geary), but its last release was 46.0 in May 2024.
- Lightweight GUI: [Claws Mail](https://www.claws-mail.org/), which calls itself "lightweight, and fast."
- Terminal: aerc (MIT) for a modern setup, NeoMutt if you already have a `.muttrc`, Alpine if you want menus.
- Microsoft 365 deadline: Microsoft disables Exchange Web Services (EWS) in Exchange Online for good on April 1, 2027. Plan around clients that use Graph or IMAP.

## Linux email clients compared

Release data pulled on December 8, 2026 from each project's repository or Flathub. "Microsoft 365" means a work or school account in Exchange Online, not on-premises Exchange.

| Client | Best fit | Latest release | License | Microsoft 365 | Gmail sign-in | PGP |
|---|---|---|---|---|---|---|
| Thunderbird | Any desktop | 161.0, Nov 24, 2026 (ESR 153.8.0) | MPL-2.0 | Graph (154+) or EWS, mail only; IMAP with OAuth2 | OAuth2 | Built in |
| Betterbird | Any desktop | 153.8.0esr-bb14, Nov 21, 2026 | MPL-2.0 | As Thunderbird ESR 153: EWS, IMAP with OAuth2 | As Thunderbird | Built in |
| Evolution | GNOME | 3.62.2, Nov 27, 2026 | LGPL/GPL, per file | EWS and Microsoft 365 (Graph) backends | OAuth2 or GNOME Online Accounts | GnuPG |
| KMail (Kontact) | KDE Plasma | 6.8.3, Nov 5, 2026 | GPL-2.0+ | EWS resource with OAuth2 | Built in | OpenPGP, PGP/MIME, S/MIME |
| Geary | GNOME | 46.0, May 20, 2024 | LGPL-2.1+ | No Exchange backend; Outlook via GNOME Online Accounts | GNOME Online Accounts | None |
| Claws Mail | Any (GTK 3) | 4.4.1, Dec 7, 2026 | GPL-3.0 | IMAP OAuth2, your own app registration | OAuth2, your own client ID | Plugins |
| Mailspring | Any (Electron) | 1.26.2, Oct 22, 2026 (2.0 in RC) | GPL-3.0 | IMAP with Microsoft 365 OAuth; no EWS | OAuth2 | Community plugins |
| aerc | Terminal | 0.22.1, Dec 2, 2026 | MIT | IMAP XOAUTH2, your own client ID | OAUTHBEARER | GnuPG |
| NeoMutt | Terminal | 20260616, Jun 16, 2026 | GPL-2.0 | IMAP XOAUTH2 via helper script | Via helper script | GPGME |
| Alpine | Terminal | 2.26, Jun 3, 2022 (alpha 2.29.99, May 2026) | Apache-2.0 | IMAP XOAUTH2 | XOAUTH2 | S/MIME only |

GitHub stars, for the projects hosted there: Mailspring 18,058, NeoMutt 3,877, Betterbird's patch repo 1,047. aerc's GitHub copy is a [read-only mirror](https://github.com/rjarry/aerc) of its sourcehut repo, and Evolution, Geary, KMail and Claws Mail live on their own forges, so stars don't compare them fairly.

## Which email client does Ubuntu ship?

Ubuntu 26.04 LTS ships Thunderbird, but only with the "Extended selection" install. Ubuntu's installer source maps "Extended selection" to the `ubuntu-desktop` package and "Default selection" ("Just the essentials, web browser and basic utilities") to `ubuntu-desktop-minimal`, per [canonical/ubuntu-desktop-provision](https://github.com/canonical/ubuntu-desktop-provision). On [packages.ubuntu.com](https://packages.ubuntu.com/resolute/ubuntu-desktop), `ubuntu-desktop` recommends `thunderbird` and `ubuntu-desktop-minimal` doesn't. So if you clicked through the defaults, you have no mail app.

On Ubuntu, the `thunderbird` deb is a transitional package (version `2:1snap1`) that installs the snap. The snap's stable channel carries the Release build, 161.0 as of December 8, 2026, and an `esr` track carries 153.8.0esr. Linux Mint builds its own deb instead: Mint 22.3's repository has `thunderbird 1:153.8.0esr+linuxmint1`, so Mint users get the ESR branch from `apt`. Debian 13 (trixie) also ships ESR.

That split matters for Microsoft 365, as the next section explains.

## Install commands for every distro

Package names checked on December 8, 2026 against Ubuntu 26.04, Debian 13, Fedora 45, Arch and Flathub.

| Client | Ubuntu, Debian, Mint | Fedora | Arch | Flathub ID |
|---|---|---|---|---|
| Thunderbird | `thunderbird` | `thunderbird` | `thunderbird` | `org.mozilla.thunderbird` |
| Betterbird | Third-party APT repo or PPA | COPR | AUR | `eu.betterbird.Betterbird` |
| Evolution | `evolution evolution-ews` | `evolution evolution-ews` | `evolution evolution-ews` | `org.gnome.Evolution` |
| KMail | `kmail` (or `kontact`) | `kmail` | `kmail` | `org.kde.kontact` |
| Geary | `geary` | `geary` | `geary` | `org.gnome.Geary` |
| Claws Mail | `claws-mail claws-mail-pgpmime` | `claws-mail claws-mail-plugins-pgp` | `claws-mail` | `org.claws_mail.Claws-Mail` |
| Mailspring | `.deb` from the site, or snap | `.rpm` from the site | Not in official repos | `com.getmailspring.Mailspring` |
| aerc | `aerc` | `aerc` | `aerc` | None |
| NeoMutt | `neomutt` | `neomutt` | `neomutt` | None |
| Alpine | `alpine` | `alpine` | Not in official repos | None |

On Ubuntu, the apt packages in that column other than Thunderbird come from the universe component. A Flatpak install looks the same on every distro:

```bash
flatpak install flathub org.gnome.Evolution
```

Repository versions lag. Ubuntu 26.04 has Evolution 3.56.2, KMail 25.12.3 and aerc 0.21.0; Debian 13 has KMail 24.12.3 and aerc 0.20.0. Flathub tends to carry the newest build: Evolution 3.62.2 and Kontact 26.08.3 on December 8, 2026.

## The Microsoft 365 catch: EWS ends April 1, 2027

Microsoft's Exchange team [wrote](https://techcommunity.microsoft.com/blog/exchange/exchange-online-ews-your-time-is-almost-up/4492361) on February 5, 2026 that EWS blocking in Exchange Online starts October 1, 2026, tenant by tenant, and that "Starting with April 1, 2027, EWS will be fully and permanently disabled." On-premises Exchange Server keeps EWS. For Linux users with a work account in Microsoft 365, that means:

- Thunderbird Release (154 and later) talks Microsoft Graph. The Thunderbird team's [September 2, 2026 post](https://blog.thunderbird.net/2026/09/thunderbird-desktop-new-protocol-support-microsoft-graph-api/) says ESR 153 "supports the EWS protocol, but does not support the Microsoft Graph API," and that calendar and address book don't work over either yet. On Debian or Mint, where `apt` gives you ESR, use the Flatpak or Ubuntu's snap for Graph.
- Evolution's `evolution-ews` package contains two backends, [`EWS` and `Microsoft365`](https://gitlab.gnome.org/GNOME/evolution-ews/-/tree/master/src), and its NEWS file shows active work on Microsoft 365 mail, calendar and address book in late 2026.
- KMail reaches Microsoft 365 through its EWS resource, which is on the clock. IMAP with OAuth2 for non-Gmail accounts is still an open request in KDE [bug 457233](https://bugs.kde.org/show_bug.cgi?id=457233), status CONFIRMED.
- IMAP is not part of the EWS shutdown, so clients that sign in to Microsoft 365 over IMAP with OAuth2 (Thunderbird, Claws Mail, Mailspring, aerc, NeoMutt, Alpine) keep working, as long as your admin allows IMAP.

## Thunderbird: the best email client for Linux for most people

[Thunderbird](https://www.thunderbird.net/) describes itself on Flathub as an "email, newsfeed, chat, and calendaring client." It's MPL-2.0 and packaged by every distro I checked. OpenPGP has been built in since version 78; the [Mozilla wiki](https://wiki.mozilla.org/Thunderbird:OpenPGP) says it "no longer requires the installation of external software." Native Exchange mail arrived in [Thunderbird 145](https://blog.thunderbird.net/2025/11/thunderbird-adds-native-microsoft-exchange-email-support/) over EWS, and Graph followed in 154. For Gmail and Outlook.com, Thunderbird's [autoconfig database](https://autoconfig.thunderbird.net/v1.1/gmail.com) sets IMAP and SMTP to OAuth2, so you sign in on Google's or Microsoft's own login page rather than with an app password.

```bash
sudo apt install thunderbird        # Ubuntu (snap), Debian and Mint (ESR deb)
sudo dnf install thunderbird        # Fedora
flatpak install flathub org.mozilla.thunderbird   # any distro, Release channel
flatpak install flathub org.mozilla.thunderbird_esr   # ESR channel
```

The catch: which build you get decides which features you get. Debian and Mint give you ESR 153 (EWS only), while Ubuntu's snap and the Flatpak give you Release 161 (Graph too). The Flathub build is x86_64 only per Flathub's metadata, so on an ARM laptop use your distro's package. And the old `org.mozilla.Thunderbird` Flathub ID, which many guides still print, is flagged end of life and stuck on 140.10.2esr.

## Betterbird: Thunderbird with the paper cuts fixed

[Betterbird](https://www.betterbird.eu/) calls itself "a fine-tuned version of Mozilla Thunderbird." On Linux the additions that matter are system tray support and minimize to tray, a multi-line message list, vertical tabs and account colours. It tracks Thunderbird ESR (153.8.0esr-bb14, tagged November 21, 2026 in its [patch repo](https://github.com/Betterbird/thunderbird-patches)).

```bash
flatpak install flathub eu.betterbird.Betterbird
```

The site also lists a Fedora COPR, the AUR, a third-party APT repository and a Launchpad PPA. The catch: because it follows ESR 153, it has EWS but not Microsoft Graph, so Microsoft 365 users should plan on IMAP or on Thunderbird Release before April 2027.

## Evolution: the GNOME pick, and the best for Exchange

[Evolution](https://gitlab.gnome.org/GNOME/evolution) is GNOME's groupware client; its Flathub summary is "Manage your email, contacts and schedule." Version 3.62.2 shipped November 27, 2026, and the repository had commits the day before I checked. Gmail sign-in uses either GNOME Online Accounts or Evolution's own OAuth2 services for [Google, Outlook and Yahoo](https://gitlab.gnome.org/GNOME/evolution-data-server/-/tree/master/src/libedataserver). PGP goes through GnuPG, set up per account as the [Evolution help](https://help.gnome.org/users/evolution/stable/mail-encryption-gpg-set-up.html.en) describes.

```bash
sudo apt install evolution evolution-ews   # Ubuntu, Debian, Mint
sudo dnf install evolution evolution-ews   # Fedora
flatpak install flathub org.gnome.Evolution  # EWS module included
```

The Flathub [manifest](https://github.com/flathub/org.gnome.Evolution) builds `evolution-ews` into the Flatpak, so there's nothing extra to add. The catch: the interface is dense, built for people who want mail, calendar and contacts in one window, and on KDE it pulls in a lot of GNOME libraries.

## KMail and Kontact: the KDE Plasma pick

[KMail](https://apps.kde.org/kmail2/) supports "POP3, IMAP, Microsoft Exchange (EWS) and more," and its encryption support covers "inline OpenPGP, PGP/MIME and S/MIME," with key validity shown in the composer. It's part of Kontact, KDE's personal information manager suite. The latest KMail is 6.8.3 (KDE Gear 26.08.3), released November 5, 2026.

```bash
sudo apt install kmail      # or kontact for the full suite
sudo dnf install kmail
flatpak install flathub org.kde.kontact
```

There's no separate KMail on Flathub; the Kontact Flatpak includes it. The catch: Microsoft 365 setup goes through the EWS resource and, per KDE's own [Userbase guide](https://userbase.kde.org/Kmail/Configuring_Kmail/Accounts/Office_365), means entering dummy credentials, switching to "OAuth2 (Office 365)" and typing the EWS URL by hand. With EWS ending on April 1, 2027, that route has months left. On GNOME you'd also be pulling in a large share of KDE's libraries.

## Geary: simple, conversation-first, slow to release

[Geary](https://gitlab.gnome.org/GNOME/geary) is the GNOME mail app for people who want Gmail-style threads and nothing else. It picks up Gmail and Outlook accounts from GNOME Online Accounts; its [account code](https://gitlab.gnome.org/GNOME/geary/-/blob/main/src/client/accounts/accounts-manager.vala) opens GNOME's `google` and `windows_live` providers. Its engine has IMAP and SMTP only, with no Exchange backend.

```bash
sudo apt install geary
sudo dnf install geary
flatpak install flathub org.gnome.Geary
```

The catch: Geary's last release is 46.0 from May 20, 2024. The repository still gets commits, most recently Flatpak build fixes, but there's been no release in 2.5 years. It has no PGP support either; the tracking [issue for GPG](https://gitlab.gnome.org/GNOME/geary/-/issues/6) has been open since June 2018. Outside GNOME you lose the Online Accounts integration that makes setup easy.

## Claws Mail: the lightweight GUI pick

[Claws Mail](https://www.claws-mail.org/) describes itself as "The user-friendly, lightweight, and fast e-mail client." The 4.x releases use GTK 3, and 4.4.1 came out on December 7, 2026. Features live in plugins: PGP/Core, PGP/Inline and PGP/MIME (all needing GnuPG and GPGME), plus two HTML viewers, Fancy (WebKit) and LiteHTML.

```bash
sudo apt install claws-mail claws-mail-pgpmime
sudo dnf install claws-mail claws-mail-plugins-pgp
flatpak install flathub org.claws_mail.Claws-Mail
```

The catch is OAuth2. Claws Mail supports it for Gmail and Microsoft, but the [OAuth2 FAQ](https://claws-mail.org/faq/index.php/Oauth2) has you create your own Google Cloud project and client ID, or register your own app in Microsoft Entra ID, and paste the IDs in. For a work account, that registration may need admin approval. Plain text first and HTML through a plugin also feels dated next to Thunderbird.

## Mailspring: the modern-looking one

[Mailspring](https://github.com/Foundry376/Mailspring) (GPL-3.0, 18,058 stars) is an Electron app with a C++ sync engine that runs on your machine; the README says it "does not send your email credentials to the cloud." The [FAQ](https://www.getmailspring.com/docs/faq) is direct about Microsoft: "Exchange Web Services and ActiveSync aren't supported, but IMAP and Microsoft 365 OAuth are." Version 2.0 is in release candidates (2.0.1-rc2 on December 6, 2026) and, per the [rc1 notes](https://github.com/Foundry376/Mailspring/releases/tag/2.0.0-rc1), adds a built-in calendar that syncs Outlook and Office 365 calendars through Microsoft Graph.

```bash
flatpak install flathub com.getmailspring.Mailspring
sudo snap install mailspring
```

There are also `.deb` and `.rpm` downloads on its site. The catch: a free [Mailspring ID](https://www.getmailspring.com/docs/what-is-a-mailspring-id) is optional, but snooze, send later and read receipts need one and come with weekly caps; Pro is $8 a month as of December 8, 2026. PGP exists only as [community plugins](https://github.com/Foundry376/Mailspring/blob/master/docs/community-plugins.md). It's also the largest Flathub install in this list, at 464 MB.

## aerc: the modern terminal client

[aerc](https://aerc-mail.org/) is a terminal client in Go, MIT licensed, with "IMAP, Maildir, Notmuch, Mbox and JMAP backends," "Vim-style keybindings" and an embedded terminal for writing mail. PGP signing and encryption go through GnuPG. Version 0.22.1 was tagged on [sourcehut](https://git.sr.ht/~rjarry/aerc/refs) on December 2, 2026.

```bash
sudo apt install aerc
sudo dnf install aerc
```

For Gmail or Microsoft 365, the [aerc-imap man page](https://git.sr.ht/~rjarry/aerc/tree/master/item/doc/aerc-imap.5.scd) documents `imaps+oauthbearer://` and `imaps+xoauth2://` sources with a `token_endpoint` and `client_id`, so like Claws Mail you bring your own OAuth client. The catch: Debian 13 ships 0.20.0, more than a year behind, and HTML mail needs external filters such as `w3m`.

## NeoMutt and Alpine: the veterans

[NeoMutt](https://github.com/neomutt/neomutt) (GPL-2.0, 3,877 stars) is the Mutt fork that still ships several releases a year: 20260406, 20260504 and 20260616 so far in 2026. Its [guide](https://neomutt.org/guide/optionalfeatures#oauth) calls OAuth "preliminary" and "provided via external scripts": `mutt_oauth2.py` from its `contrib` folder for Office 365, set through `imap_oauth_refresh_command`. PGP runs through GPGME when you set [`crypt_use_gpgme`](https://neomutt.org/guide/reference#crypt-use-gpgme).

[Alpine](https://repo.or.cz/alpine.git) (Apache-2.0) is the menu-driven option. Every distro ships 2.26, from June 3, 2022, whose built-in help lists XOAUTH2 for Gmail (2.22), Outlook (2.23) and Yahoo (2.24). The same help says its S/MIME "is not compatible with and does not help with PGP," so PGP means external filters. Upstream tagged an alpha, 2.29.99, on May 3, 2026, and its commit log through June 2026 is mostly work on a new Microsoft Graph driver.

```bash
sudo apt install neomutt alpine
sudo dnf install neomutt alpine
```

The catch for both: you'll spend an evening on config files and OAuth helpers before the first message arrives.

## Webmail as an app: Tangram

If your mail lives in Gmail or Outlook on the web and you just want it out of a browser tab, [Tangram](https://github.com/sonnyp/Tangram) describes itself as a "Browser for your pinned tabs." Pin Gmail or Outlook on the web and it lives in its own app window. Version 3.6 shipped September 25, 2026, and the Flatpak is about 1 MB installed on top of the GNOME runtime.

```bash
flatpak install flathub re.sonny.Tangram
```

The catch: it's webmail in a frame. No offline mail, no PGP, no unified inbox.

## Lightweight email clients for old hardware

I haven't measured RAM use, and I won't make up numbers. What I can cite:

- Terminal clients (aerc, NeoMutt, Alpine) need no GUI toolkit at all and run over SSH, which makes them the lightest option by design.
- Of the full mail clients in this post, Claws Mail and Geary are the smallest on Flathub: 39 MB and 28 MB installed, against 359 MB for Thunderbird, 456 MB for Kontact and 464 MB for Mailspring. Those sizes exclude the shared runtime, and disk size is not memory use, but the gap is large.
- Fedora's package summary calls Geary "A lightweight email program designed around conversations," and Claws Mail calls itself lightweight on its homepage.

For a 2010s laptop with a GTK desktop, I'd start with Claws Mail. If you're comfortable in a terminal, aerc.

## What I left out

- **Sylpheed.** Its [homepage](https://sylpheed.sraoss.jp/en/) lists 3.7 from January 31, 2018 as the stable version and a 3.8 beta from September 2022. It's gone from Ubuntu after 24.04 and from Debian testing, and I found no OAuth2 support.
- **Self-hosted mail servers.** If "email software for Linux" means the server side, that's a different job; see my [self-hosted email server comparison](/posts/best-self-hosted-email-server/).
- **Proprietary clients.** They're covered, with Windows and macOS, in the free email clients post linked at the top.

## How I'd choose

- You want one app that works and keeps working: Thunderbird. Use the Flatpak or Ubuntu's snap if you need Microsoft 365 over Graph.
- GNOME, and your job runs on Microsoft 365 calendars: Evolution with `evolution-ews`.
- KDE Plasma: KMail for Gmail and personal IMAP accounts. For Microsoft 365 after April 1, 2027, run Thunderbird alongside it.
- GNOME, personal Gmail, minimal fuss: Geary, accepting the release gap.
- Old hardware: Claws Mail, or a terminal client.
- Terminal: aerc for a fresh start, NeoMutt if you have years of muttrc.
- You like Thunderbird but want tray support and a multi-line list: Betterbird.
- Looks matter most: Mailspring.

## Gotchas before you switch

- Flathub renamed Thunderbird. Install `org.mozilla.thunderbird`; `org.mozilla.Thunderbird` is end of life.
- Ubuntu's `apt install thunderbird` gives you a snap. If you'd rather not use snaps, the Flathub build is the same Release channel.
- ESR versus Release changes features, not only update speed: on ESR 153 there is no Microsoft Graph.
- Clients that ask for your own OAuth client ID (Claws Mail, aerc, NeoMutt) can hit "Need admin approval" on managed Microsoft 365 tenants. Ask IT before you migrate.
- A Flatpak client reads GnuPG keys only through the folders it's granted. Thunderbird's Flatpak gets `~/.gnupg`, per its Flathub permissions; check others before relying on external keys.

## FAQ

### What is the best email client for Ubuntu?

Thunderbird. It's the client Ubuntu itself ships with the Extended selection install, and `sudo apt install thunderbird` gets it as a snap on any Ubuntu install. On Ubuntu's GNOME desktop, Evolution is the alternative if you need Exchange or Microsoft 365 calendars.

### Does Ubuntu come with an email client?

Only if you pick "Extended selection" during install, which adds Thunderbird. The "Default selection" in Ubuntu 26.04 LTS installs no email client.

### Can I use Outlook on Linux?

Your practical options are Outlook on the web (Tangram can pin it as an app), Thunderbird (Microsoft Graph since 154 or IMAP), Evolution's Microsoft 365 backend, or any client that supports IMAP with Microsoft OAuth2.

### What is the most lightweight email client for Linux?

A terminal client: aerc, NeoMutt or Alpine. For a graphical app, Claws Mail calls itself lightweight and is one of the smallest on Flathub at 39 MB installed.

### Is Geary still maintained?

The code is, slowly: the repository had commits on December 8, 2026. But the last release is 46.0 from May 2024, so work done since then hasn't shipped in a release.

### Which Linux email client supports PGP?

Thunderbird and Betterbird have it built in. Evolution, Claws Mail (plugins), aerc and NeoMutt use GnuPG, and KMail lists OpenPGP, PGP/MIME and S/MIME. Geary has none, and Alpine supports S/MIME but not PGP.

Pick one, import a single account first, and keep webmail open for a week before you trust it with everything.
