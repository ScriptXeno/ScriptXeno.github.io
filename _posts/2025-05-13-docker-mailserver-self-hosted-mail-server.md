---
title: "docker-mailserver: Setup, Ports, RAM and What It Leaves Out"
seo_title: "docker-mailserver Setup Guide: Compose, Ports, RAM, Relay"
description: "docker-mailserver runs a full mail server in one container, with no web UI or webmail. Real RAM needs, ports, setup commands, relay option and alternatives."
author: oceanofanything
date: 2025-05-13
categories: [GitHub Projects, Self-Hosting, Email Server]
tags: [self-hosted email, docker, email security, self-hosted]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-13-docker-mailserver-self-hosted-mail-server-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-13-docker-mailserver-self-hosted-mail-server-images@main/cover-v2-800w.webp
  alt: "Blue shipping container doors lettered docker and mailserver: one Compose file, your own mail"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
last_modified_at: 2026-12-28 02:00:00 +0530
---

[docker-mailserver](https://github.com/docker-mailserver/docker-mailserver) (DMS) is a complete mail server in one Docker container. It sends and receives mail with Postfix, stores it with Dovecot, and is set up with a Compose file, an environment file and a command-line tool. It's free under the MIT licence and can run in 512 MB of RAM.

Pick it if you're comfortable with config files and already use a mail app such as Thunderbird. **It has no admin website and no webmail.** If you want either included, use mailcow, Mailu or Mox instead.

Two defaults need changing before real use: TLS is off and Fail2Ban is off. The steps below cover both. Spam filtering with Rspamd is on by default since version 18.

> **Already running it? Update to 18.0.1.** This release, from 24 December 2026, [fixes a security hole](https://github.com/docker-mailserver/docker-mailserver/releases/tag/v18.0.1) in every version since 10.3.0. On a default setup with aliases, the owner of one account could sometimes log in as another account's alias. Versions 16 and 17 don't have the fix. See [updating from 17 to 18](#updating-from-version-17-to-18) first, because 18 changes a lot of settings.
{: .prompt-warning }

This guide is based on the project's docs and source code for v18.0.1, the current release as of 28 December 2026. It isn't a hands-on review.

## What you need first

| Requirement | Detail |
|---|---|
| Server | A Linux host. Windows and macOS aren't supported |
| CPU and RAM | 1 vCore and 2 GB RAM recommended, 512 MB minimum without ClamAV |
| Processor type | amd64 or arm64 |
| IP address | Static, with a PTR (reverse DNS) record you can set |
| Ports | 25 open in both directions, plus the client ports below |
| Domain | One where you control the DNS |

The RAM figures come from the [DMS FAQ](https://docker-mailserver.github.io/docker-mailserver/latest/faq/). ClamAV, the virus scanner, is what changes them. It loads about 850 MB of signatures into memory, and the FAQ says you may need 3 GB if you can't use swap. It's off by default.

**Check port 25 before anything else.** Many cloud hosts block outbound port 25, and without it you can't deliver mail directly. Our [self-hosted email server comparison](/posts/best-self-hosted-email-server/) has a table of what the big hosts do. If yours won't open it, use a relay, covered below.

## Which ports to open

| Port | Used for | On by default |
|---|---|---|
| 25 | Receiving mail from other servers, and sending to them | Yes |
| 465 | Your mail app sending mail, TLS from the start | Yes |
| 587 | Your mail app sending mail, STARTTLS | Yes |
| 993 | Your mail app reading mail (IMAP), TLS from the start | Yes |
| 143 | Your mail app reading mail (IMAP), STARTTLS | Yes |
| 110 and 995 | POP3 | No |

The docs [recommend 465 and 993](https://docker-mailserver.github.io/docker-mailserver/latest/config/security/understanding-the-ports/) for mail apps, because the connection is encrypted from the first byte.

## How to set up docker-mailserver

Commands are for version 18.0.1, from the official [usage guide](https://docker-mailserver.github.io/docker-mailserver/latest/usage/) and TLS page. Replace `example.com` with your domain throughout.

### 1. Create the basic DNS records

- **A record**: `mail.example.com` points to your server's IP.
- **MX record**: `example.com` points to `mail.example.com`.
- **PTR record**: your IP points back to `mail.example.com`. You set this at your hosting provider, not in your domain's DNS.

### 2. Download the two config files

```bash
DMS_GITHUB_URL="https://raw.githubusercontent.com/docker-mailserver/docker-mailserver/v18.0.1"
wget "${DMS_GITHUB_URL}/compose.yaml"
wget "${DMS_GITHUB_URL}/mailserver.env"
```

The address names the release on purpose. Many guides point at `master`, where `mailserver.env` was [removed on 26 December 2026](https://github.com/docker-mailserver/docker-mailserver/pull/5026), so that download now fails with a 404.

In `compose.yaml`, change `hostname: mail.example.com` to your own. Also look at the image line:

```yaml
image: ghcr.io/docker-mailserver/docker-mailserver:latest
```

`latest` moves to the next major version as soon as it's out, and major versions here do break things. Use `:18` to stay on version 18 and still get its fixes. The same image is on Docker Hub as `docker.io/mailserver/docker-mailserver`.

### 3. Get a TLS certificate

DMS doesn't request certificates itself. This runs Certbot once, and needs port 80 reachable from the internet:

```bash
docker run --rm -it \
  -v "${PWD}/docker-data/certbot/certs/:/etc/letsencrypt/" \
  -v "${PWD}/docker-data/certbot/logs/:/var/log/letsencrypt/" \
  -p 80:80 \
  certbot/certbot certonly --standalone -d mail.example.com
```

Then add this to the `mailserver` service in `compose.yaml`, keeping the volumes already there:

```yaml
    environment:
      - SSL_TYPE=letsencrypt
    volumes:
      - ./docker-data/certbot/certs/:/etc/letsencrypt
```

**Don't skip this step.** With `SSL_TYPE` empty, which is the default, DMS accepts passwords over unencrypted connections. Its own startup log calls that ["INSECURE"](https://github.com/docker-mailserver/docker-mailserver/blob/v18.0.1/rootfs/usr/local/lib/dms/helpers/ssl.sh) and says not to use it in production.

Certificates expire, so [automate the renewal](https://docker-mailserver.github.io/docker-mailserver/latest/config/security/ssl/).

### 4. Turn on login protection

Since version 18, [Rspamd](https://docker-mailserver.github.io/docker-mailserver/latest/config/security/rspamd/) is on by default. It scores spam and checks SPF, DKIM and DMARC, so there's nothing to switch on. Two lines in `mailserver.env` are still worth changing:

- `ENABLE_FAIL2BAN=1` blocks IPs that keep failing to log in. Also change `cap_add: []` in `compose.yaml` to a list with `NET_ADMIN` in it, or the bans won't work.
- `SPOOF_PROTECTION=1` stops one user sending mail as another. The docs mark the default, off, as "not recommended".

### 5. Start it and add an account

```bash
docker compose up -d
docker exec -ti mailserver setup email add user@example.com
```

Add the first account within two minutes. Otherwise DMS shuts down and restarts. Then add the usual postmaster address:

```bash
docker exec -ti mailserver setup alias add postmaster@example.com user@example.com
```

### 6. Add DKIM, SPF and DMARC

```bash
docker exec -it mailserver setup config dkim
```

This creates a key for signing your mail. It also prints the DNS value to publish as a TXT record at `mail._domainkey.example.com`. Then add two more TXT records, starting with a DMARC policy that only reports:

```text
example.com.         TXT  "v=spf1 mx ~all"
_dmarc.example.com.  TXT  "v=DMARC1; p=none; rua=mailto:dmarc.report@example.com"
```

Create the report address as an account or alias. Tighten the DMARC policy once the reports look clean. If you host more than one domain, run `setup config dkim domain another-example.com` for each.

Restart DMS, then send a message to a tester such as [mail-tester.com](https://www.mail-tester.com/) before you rely on the server:

```bash
docker compose down
docker compose up -d
```

Use `up` and `down`, not `start` and `stop`. The docs warn that the second pair can cause startup problems.

## Sending through a relay when port 25 is blocked

A relay is an outside service, such as Amazon SES or Mailgun, that delivers your outgoing mail. You still receive mail on your own server. In `mailserver.env`:

```env
DEFAULT_RELAY_HOST=[smtp.relay-service.com]:587
```

Then save the login the relay gave you. The command asks for the password:

```bash
docker exec -ti mailserver setup relay add-auth example.com relay-username
```

You can also put `RELAY_USER` and `RELAY_PASSWORD` in the env file, but the [relay docs](https://docker-mailserver.github.io/docker-mailserver/latest/config/advanced/mail-forwarding/relay-hosts/) prefer the command, because environment variables are easier to leak. The relay will also ask you to add its own SPF and DKIM records.

A relay only solves sending. Port 25 must still be open inbound to receive mail.

## Everyday commands

| Task | Command, after `docker exec -ti mailserver` |
|---|---|
| Change a password | `setup email update user@example.com` |
| List accounts | `setup email list` |
| Delete an account | `setup email del user@example.com` |
| Add an alias | `setup alias add info@example.com user@example.com` |
| Set a mailbox limit | `setup quota set user@example.com` |
| Unblock an IP address | `setup fail2ban unban <IP>` |
| See every command | `setup help` |

Older guides use a script called `setup.sh`. It still exists, but the docs now recommend the commands above.

To back up mail and settings, run this from the folder with your `compose.yaml`:

```bash
tar --gzip -cf "backup-$(date +%F).tar.gz" ./docker-data/dms
```

## Updates and security

To update, read the [changelog](https://github.com/docker-mailserver/docker-mailserver/blob/master/CHANGELOG.md), then run:

```bash
docker compose pull
docker compose down
docker compose up -d
```

- **Pull regularly, even with no new release.** The project checks daily for Debian updates and rebuilds the newest v16, v17 and v18 images when there are some. Older releases [don't get this](https://github.com/docker-mailserver/docker-mailserver/blob/v18.0.1/SECURITY.md). A rebuild brings newer Debian packages, not fixes to docker-mailserver itself.
- **Expect work at major versions.** Version 16 moved to Dovecot 2.4, and custom `dovecot.cf` files in the old format won't load. Version 17 replaced Redis with Valkey, so Rspamd's learned spam data from v16 is lost. Version 18 is covered below.
- **Watch IPv6.** If your host has IPv6 but Docker isn't set up for it, every IPv6 visitor can appear to come from one internal address. Fail2Ban may then ban everyone at once. The [IPv6 page](https://docker-mailserver.github.io/docker-mailserver/latest/config/advanced/ipv6/) has the fix.
- **Leave `DMS_TRUSTED_NETWORKS` at `none`** unless you know why you're changing it. It was called `PERMIT_DOCKER` before version 18. Trusting Docker's network can turn your server into an open relay that spammers use.

### Updating from version 17 to 18

Read the [changelog](https://github.com/docker-mailserver/docker-mailserver/blob/v18.0.1/CHANGELOG.md) first. These are the changes most likely to catch you out:

- **Spam and DKIM services switched.** Rspamd is on, and Amavis, OpenDKIM, OpenDMARC and policyd-spf are off, unless your `mailserver.env` says otherwise. To keep the old ones, set `ENABLE_RSPAMD=0` and turn each of them on.
- **It may refuse to start over DKIM keys.** That happens when old OpenDKIM keys exist and `ENABLE_OPENDKIM` isn't set. Either keep OpenDKIM, or set it to `0` and [move your keys to Rspamd](https://docker-mailserver.github.io/docker-mailserver/latest/config/best-practices/dkim_dmarc_spf/#dkim).
- **Two settings have new names.** `PERMIT_DOCKER` is now `DMS_TRUSTED_NETWORKS`, and `TLS_LEVEL` is now `DMS_TLS_LEVEL`. The old names are ignored, with an error in the log.
- **Custom Dovecot files and `user-patches.sh` may break.** Most files in `/etc/dovecot/conf.d/` are gone, internal scripts have moved, and the `docker` user is now `vmail`.

If you can't update yet, the project says to set `ENABLE_QUOTAS=0` and restart the container. That closes the security hole on older versions, but it also turns off mailbox limits.

## What docker-mailserver doesn't include

- **No admin panel.** Accounts are managed by command or by editing files.
- **No webmail.** Use a desktop or phone app, or run a webmail project such as Roundcube beside it.
- **No calendars or contacts.** It handles mail only.
- **No certificate requests.** You run Certbot, or use Caddy or Traefik.
- **No two-factor login of its own.** It can pass logins to an OAuth2 provider, which can enforce it.
- **No newsletter tools.** Pair it with a [bulk email sender](/posts/best-bulk-email-sender-free/), or use [BillionMail](/posts/self-host-billionmail-bulk-email-guide/), which bundles both.

Also note the message size limit of about 10 MB. Attachments grow by about a third when sent, so files over roughly 7 MB will bounce. Raise `POSTFIX_MESSAGE_SIZE_LIMIT` (in bytes) if you need more.

## docker-mailserver vs mailcow, Mailu, Stalwart and Mox

| Server | Stated minimum RAM | Admin website | Webmail | Pick it when |
|---|---|---|---|---|
| docker-mailserver | 512 MB, 2 GB recommended | No | No | You want one container and config in files |
| [mailcow](https://docs.mailcow.email/getstarted/prerequisite-system/) | 6 GiB plus 1 GiB swap | Yes | Yes | A team needs webmail, calendars and contacts |
| [Mailu](https://mailu.io/master/compose/requirements.html) | 1 GB plus 1 GB swap, 3 GB with antivirus | Yes | Yes | You want a web admin on a smaller server |
| [Stalwart](https://github.com/stalwartlabs/stalwart) | Not stated; [default limits](https://stalw.art/docs/install/requirements) add up to about 2.4 GiB | Yes | No | You want JMAP, calendars and contacts in one program |
| [Mox](https://github.com/mjl-/mox) | 512 MB | Yes | Yes | You want an all-in-one server on a small VPS and don't need Docker |

Mox is still at version 0.0.x, and its README warns to expect bugs. For 12 options in detail, see [Best Self-Hosted Email Server](/posts/best-self-hosted-email-server/).

If email is critical to your business and nobody will watch the server, a paid mailbox is the safer choice. A full disk or an expired certificate can stop your mail without anyone noticing.

## FAQ

### Is docker-mailserver free?

Yes. It's open source under the MIT licence. You pay for the server, the domain and, if you need one, a relay.

### Does docker-mailserver have a web interface?

No. There's no admin panel and no webmail. You manage it with the `setup` command and read mail in an app such as Thunderbird or Outlook.

### How much RAM does docker-mailserver need?

2 GB is recommended. 512 MB is the minimum with ClamAV off. With ClamAV on and no swap, plan for 3 GB.

### Can I run docker-mailserver on a Raspberry Pi?

The image supports arm64, so a Pi with a 64-bit system meets that requirement. The connection is the harder part. Home internet often has a changing IP address, no PTR record and a blocked port 25.

### Can docker-mailserver host more than one domain?

Yes. Add accounts for each domain with `setup email add`, then give each one its own MX, SPF, DKIM and DMARC records.

### Is docker-mailserver better than mailcow?

It's lighter: 512 MB against 6 GiB. mailcow gives you an admin website, webmail and calendars. Choose by whether you'd rather save memory or have those features.

More guides on self-hosted email are in our [email outreach hub](/email-outreach/).
