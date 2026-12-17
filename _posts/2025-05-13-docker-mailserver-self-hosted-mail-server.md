---
title: "docker-mailserver: Self-Hosted, Full-Featured Mail Solution with Docker"
description: "Explore docker-mailserver, a production-ready, secure, and flexible mail server that runs in Docker. Perfect for privacy and control."
author: oceanofanything
date: 2025-05-13
categories: [GitHub Projects, Self-Hosting, Email Server]
tags: [docker, docker-mailserver, self-hosted email, mail server, smtp, imap, email security, linux server, email hosting, dkim, spf, dmarc, postfix, dovecot, opensource, docker-compose, mailserver setup, email privacy, sysadmin, devops, system administration, email configuration, tls ssl, ldap integration, spam filtering]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-13-docker-mailserver-self-hosted-mail-server-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-13-docker-mailserver-self-hosted-mail-server-images@main/cover-v2-800w.webp
  alt: "Blue shipping container doors lettered docker and mailserver: one Compose file, your own mail"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==

hub: email-outreach
last_modified_at: 2026-12-03 12:00:00 +0530
---

## **docker-mailserver: Self-Hosted, Full-Featured Mail Solution with Docker**

Are you tired of relying on third-party email providers? Want full control of your mail environment without giving up convenience or security? You're not alone.

Welcome to the world of **docker-mailserver**: a powerful, production-ready mail server that works entirely in Docker, no rocket science required.

---

## Why You Need a Self-Hosted Mail Server

Let's face it: handing over your emails to companies like Google or Microsoft means sacrificing privacy. Whether you're running a startup, freelancing, or just value your digital freedom, hosting your own email server gives you complete control over your data.

And yes, self-hosted email doesn't have to be a nightmare.

---

## Meet docker-mailserver

[**docker-mailserver**](https://github.com/docker-mailserver/docker-mailserver) is a fully-fledged, feature-rich, and secure mail server setup, all containerized and easy to deploy. With nearly **20,000 GitHub stars** (19,797 as of December 3, 2026, MIT-licensed) and contributions from hundreds of developers, it's one of the most trusted open-source mail server stacks. The current release is [v17.0.0](https://github.com/docker-mailserver/docker-mailserver/releases/tag/v17.0.0), published on November 5, 2026.

It combines the best open-source tools into a seamless Docker-based experience.

> 🚀 Built for production use, docker-mailserver lets you go from zero to a working mail system in under 10 minutes.

---

## Key Highlights of the Project

- Deployment from a single Docker Compose file  
- SMTP and IMAP out of the box; POP3 is available but off by default  
- Spam filtering, antivirus, DKIM, SPF, and DMARC  
- Scripted user management  
- Lightweight and production-grade  
- Secure by default  

---

## Getting Started

Setting up a mail server can be intimidating. Not with this one.

### Prerequisites

- Docker Engine (v20+ recommended)  
- Docker Compose (for ease of use)  
- A domain name (e.g., `mail.yourdomain.com`)  
- Some basic Linux know-how  

### Supported Operating Systems and Environments

- Any Linux host that runs a current Docker Engine, such as Ubuntu, Debian or a Red Hat-based distro (Rocky, AlmaLinux). DMS lives inside a container, so Docker matters more than the distro.  
- Runs great on VPS providers like DigitalOcean, Linode, Hetzner, and AWS EC2  

### System Requirements

- Recommended: 1 vCore and 2 GB RAM, with swap enabled for the container ([DMS FAQ](https://docker-mailserver.github.io/docker-mailserver/latest/faq/))  
- Minimum: 1 vCore and 512 MB RAM, as long as you leave memory-hungry ClamAV switched off (it is by default)  
- 10+ GB disk space (email storage dependent)  
- A static IP address, the mail ports open, and the ability to set a PTR (reverse DNS) record. The [usage guide](https://docker-mailserver.github.io/docker-mailserver/latest/usage/) lists these as host requirements, not extras.  

---

## Core Features of docker-mailserver

### Modular & Configurable Mail Server

Behind the scenes, docker-mailserver uses:

- **Postfix** (SMTP)
- **Dovecot** (IMAP, plus POP3 if you enable it)
- **Amavis** (content filtering, on by default), with **SpamAssassin** as an opt-in spam filter
- **Rspamd** (spam filtering, opt-in)
- **ClamAV** (antivirus, opt-in)
- **OpenDKIM / OpenDMARC** (email authentication, on by default)
- **Fail2Ban** (intrusion prevention, opt-in)

Those defaults come from the [environment variable reference](https://docker-mailserver.github.io/docker-mailserver/latest/config/environment/) for v17.0.0. Anything marked opt-in gets switched on in `mailserver.env`, for example `ENABLE_RSPAMD=1` or `ENABLE_CLAMAV=1`.

### Security Features

- TLS with Let's Encrypt certificates (`SSL_TYPE=letsencrypt`; you obtain them with Certbot and mount them in)
- Optional mounting of your own SSL certs
- Brute-force protection with Fail2Ban (opt-in)
- SpamAssassin or Rspamd spam filtering (opt-in)
- Authenticated SMTP with SASL

### Fully Scripted Installation

Managing users, setting up aliases, configuring DKIM? All of that is handled by the `setup` command inside the running container (`mailserver` is the container name from the compose file below):

```bash
docker exec -ti mailserver setup email add john@yourdomain.com
docker exec -ti mailserver setup alias add hello@yourdomain.com john@yourdomain.com
docker exec -ti mailserver setup config dkim
```

The repo's `setup.sh` script still exists, but the [usage guide](https://docker-mailserver.github.io/docker-mailserver/latest/usage/) treats it as a fallback for when no DMS container is running. Create your first account within two minutes of the first start, otherwise DMS shuts down and restarts.

Simple, right? Generating the DKIM key is only half the job: you still have to publish it, along with SPF and DMARC records, in your domain's DNS. The DNS section of our [BillionMail setup guide](/posts/self-host-billionmail-bulk-email-guide/) explains what each of those records does and how to roll out DMARC safely; the same records apply here.

### Dockerized Deployment

Everything runs in containers, meaning:

- Minimal host dependencies
- Easy updates
- Isolation and portability
- Easy backup/restore

---

## Why docker-mailserver is a Game Changer

### Comparisons with Traditional Mail Servers

| Feature              | docker-mailserver  | Traditional Setup   |
| :--------------------|: ----------------- | -----------------:  |
| Ease of Setup        | ✅ Easy CLI setup  | ❌ Manual configs  |
| TLS/DKIM/SPF Support | ✅ Pre-configured  | ❌ Manual setup    |
| Resource Isolation   | ✅ Dockerized      | ❌ Host-dependent  |
| Update Process       | ✅ Docker pull     | ❌ Complex upgrade |
| Portability          | ✅ High            | ❌ Low             |

### Hassle-Free Admin Experience

From adding users to setting up complex filters, everything is done with scripts. There's no need to manually edit Postfix or Dovecot configs, unless you want to.

### Privacy and Control Over Your Mail

Self-hosting gives you peace of mind that your emails aren't being scanned or monetized. docker-mailserver lets you **own your infrastructure**.

---

## Architecture Overview

### System Components

Here's how it all fits together:

- `Postfix`: Handles sending and receiving mails
- `Dovecot`: Manages mailbox storage and retrieval
- `Amavis` or `Rspamd`: Filters spam (Amavis by default, Rspamd if you switch to it)
- `ClamAV`: Catches malware (if enabled)
- `OpenDKIM`: Ensures your mail is verifiable
- `Fail2Ban`: Keeps brute-force bots away (if enabled)

### Docker Compose Integration

A trimmed copy of the project's official [`compose.yaml` for v17.0.0](https://github.com/docker-mailserver/docker-mailserver/blob/v17.0.0/compose.yaml):

```yaml
services:
  mailserver:
    image: ghcr.io/docker-mailserver/docker-mailserver:latest
    container_name: mailserver
    # Your DNS MX record should point to this hostname
    hostname: mail.yourdomain.com
    env_file: mailserver.env
    ports:
      - "25:25"    # SMTP, server to server (no client logins here)
      - "143:143"  # IMAP4 (STARTTLS)
      - "465:465"  # ESMTP (implicit TLS)
      - "587:587"  # ESMTP (STARTTLS)
      - "993:993"  # IMAP4 (implicit TLS)
    volumes:
      - ./docker-data/dms/mail-data/:/var/mail/
      - ./docker-data/dms/mail-state/:/var/mail-state/
      - ./docker-data/dms/mail-logs/:/var/log/mail/
      - ./docker-data/dms/config/:/tmp/docker-mailserver/
      - /etc/localtime:/etc/localtime:ro
    restart: always
    stop_grace_period: 1m
```

If you turn on Fail2Ban, also add `cap_add: [NET_ADMIN]` to the service, as the comment in the official file says. The image is published on both GitHub Container Registry and Docker Hub (`docker.io/mailserver/docker-mailserver`).

## Mail Flow Diagram (Explained)

1. Mail arrives via `SMTP`: port 25 from other servers, 465 or 587 from your own logged-in clients
2. Checked by Amavis (the default) or Rspamd, plus ClamAV if you've turned it on
3. Stored by Dovecot in `/var/mail`
4. Retrieved securely by clients via IMAP, or POP3 if you've enabled it

---

## How to Add Users and Manage Mailboxes

Managing users is simplified with the `setup` command that ships inside the container. Here are some of the most common commands:

### ✅ Add a New Mail User

```bash
docker exec -ti mailserver setup email add john@example.com
```

### ✅ Change a User Password

```bash
docker exec -ti mailserver setup email update john@example.com
```

### ✅ Create an Alias

```bash
docker exec -ti mailserver setup alias add info@example.com john@example.com
```

### ✅ Remove a User

```bash
docker exec -ti mailserver setup email del john@example.com
```

These scripts eliminate complex configurations and make day-to-day operations extremely admin-friendly.

---

## Advanced Features You'll Love

### 🔒 **Authentication Options (SASL and OAuth2)**

docker-mailserver has no two-factor login of its own. It supports SASL authentication, and it can hand logins to an OAuth2 provider (`ENABLE_OAUTH2=1`, see the [environment reference](https://docker-mailserver.github.io/docker-mailserver/latest/config/environment/)), so any 2FA you need is enforced by that provider.

### 📚 **LDAP and Active Directory Support**

You can configure the server to use LDAP or AD for centralized user management, perfect for larger teams or organizations.

### 🗂️ **TLS via Let's Encrypt**

DMS doesn't request certificates by itself. You get them with Certbot, mount the `letsencrypt` folder into the container and set `SSL_TYPE=letsencrypt`, or you mount certificates from elsewhere. Renewals are your job too: the [SSL/TLS docs](https://docker-mailserver.github.io/docker-mailserver/latest/config/security/ssl/) suggest automating them.

### 📜 **Logs & Monitoring**

Integrated with Docker logging mechanisms, you can monitor your mail flow using standard Docker tools or external services like ELK Stack or Promtail + Grafana.

---

## Community & Documentation

One of the best things about docker-mailserver is its **strong documentation and active community**.

- 📖 [Official Docs](https://docker-mailserver.github.io/docker-mailserver/latest/)
- 💬 [GitHub Discussions](https://github.com/docker-mailserver/docker-mailserver/discussions)
- 🐛 [Issue Tracker](https://github.com/docker-mailserver/docker-mailserver/issues)
- 🌟 [GitHub Stars](https://github.com/docker-mailserver/docker-mailserver)

The documentation is thorough, versioned, and constantly maintained. Whether you're a beginner or a sysadmin, everything is explained clearly.

---

## Real-World Use Cases

- **Freelancers and Small Teams:** Own your brand domain and email without paying monthly fees to third-party services.
- **Privacy Enthusiasts:** Host your mail on your terms, with no tracking or surveillance.
- **Startups:** Custom domains, secure email, and no vendor lock-in.
- **Developers & Sysadmins:** Easily script, backup, and automate your entire mail flow.
- **Newsletters and bulk sending:** docker-mailserver handles delivery, not campaigns. Pair it with a sender such as listmonk or phpList; our [comparison of open-source bulk email senders](/posts/best-bulk-email-sender-free/) covers which one fits. If you'd rather have the mail server and campaign tool in one stack, [BillionMail](/posts/self-host-billionmail-bulk-email-guide/) bundles both.

---

## Final Thoughts: Is docker-mailserver Worth It?

If you've ever wanted full control over your mail system without pulling your hair out, docker-mailserver is your answer.

It's modern, secure, and incredibly flexible. Whether you're a dev who wants a reliable inbox or a sysadmin tired of managing clunky mail stacks, this project will save you time, money, and frustration.

> 🧠 **Pro Tip:** Combine it with tools like Traefik, Watchtower, and GitOps workflows to supercharge your self-hosted infrastructure.
{: .prompt-info }

---

## Useful Resources

More on self-hosted email and sending at scale is collected in our [open-source email outreach hub](/email-outreach/).

- [Official GitHub Repository](https://github.com/docker-mailserver/docker-mailserver)
- [Project Website and Docs](https://docker-mailserver.github.io/docker-mailserver/latest/)
- [Docker Hub Image](https://hub.docker.com/r/mailserver/docker-mailserver)
- [Quick Start Guide](https://docker-mailserver.github.io/docker-mailserver/latest/usage/)

---

## Conclusion

docker-mailserver empowers you to take back control of your inbox. With Docker simplicity, enterprise-level features, and robust community support, it's more than just a mail server: it's a self-hosted email revolution.

So, whether you're launching a SaaS or just want to say goodbye to Gmail snooping, spin up docker-mailserver today and start sending secure, self-hosted email in minutes.

---

> 📨 Still using Gmail for your domain? It's time to level up. Try docker-mailserver and own your emails completely.
{:.prompt-tip}
