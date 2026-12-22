---
title: "Best PHP Email Library in 2026: We Checked 1,827 Mail Packages on Packagist"
seo_title: "Best PHP Email Library 2026: Symfony Mailer vs PHPMailer (Data)"
description: "We pulled every Packagist package for mail, email, mailer, SMTP and newsletters: downloads, releases, PHP versions, abandoned flags and security advisories. Which PHP email library to use, which to drop, and the December 2026 fixes to install."
author: oceanofanything
date: 2027-01-25 09:00:00 +0530
categories: [Developer Platforms]
tags: [original research, self-hosted email, open-source]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-25-best-php-email-library-images@main/2027-01-25-best-php-email-library.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-25-best-php-email-library-images@main/thumb-800w.webp
  alt: "A red post box with a LAST COLLECTION plate listing Symfony Mailer (15 Dec 2026) and PHPMailer (7 Dec 2026), with SwiftMailer and Laminas Mail struck through and stickered OUT OF USE, beside the headline The best PHP email library in 2026"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
---
Most "best PHP email library" lists name the same three projects and stop there. We wanted the whole picture: every package on Packagist that turns up for mail, email, mailer, SMTP, newsletter or bulk-mail, with its downloads, last release, minimum PHP version, abandoned flag and security advisories. That came to **1,827 packages**.

## The short answer

- **New project, PHP 8.2 or newer: use [Symfony Mailer](https://symfony.com/doc/current/mailer.html).** It's the most-installed sending library this month (38 million downloads), it had 46 releases in the past year, and Laravel's mail system is built on it. You don't need the rest of Symfony.
- **Plain PHP, an old host or a small script: use [PHPMailer](https://github.com/PHPMailer/PHPMailer).** Its latest release still installs on PHP 5.5 and up, and it's the most-starred PHP mail project (22,360 stars).
- **Drop SwiftMailer, Laminas Mail and Zend Mail.** All three are marked abandoned on Packagist, yet SwiftMailer still gets about 2.2 million downloads a month.
- **Use a provider's SDK only for features beyond sending**, like templates, contact lists or analytics. For plain sending through SendGrid, Mailgun, Postmark, Amazon SES or Brevo, a Symfony Mailer transport does the job.

## Update first: December 2026 security fixes

Both main libraries shipped fixes in December 2026. If you use either one, check your installed version before reading further.

| Library | Fixed in | What the advisories cover |
|---|---|---|
| PHPMailer | **7.4.0** (latest 7.5.0) | Six advisories published 4 December 2026: header injection through unvalidated MIME type and DKIM properties, address injection with SMTPUTF8 on non-SMTP mailers, unescaped attachment filenames, malformed punycode addresses, a ReDoS in `html2text()` |
| Symfony Mailer | **8.2.2, 8.1.15, 7.4.27, 6.4.53 or 5.4.59**, by branch | Bare line feeds that let message content be sent as SMTP commands (CVE-2026-149610), S/MIME messages revealing Bcc recipients (CVE-2026-151733), and two November STARTTLS man-in-the-middle fixes in the 7.4 and 8.x branches |

```sh
composer show phpmailer/phpmailer symfony/mailer   # what you have
composer update phpmailer/phpmailer symfony/mailer
```
{: .nolineno }

Source: the [Packagist security advisories API](https://packagist.org/apidoc#list-security-advisories), read 22 December 2026.

## How we checked

On 20 December 2026 a script queried Packagist's search API for six terms (mail, email, mailer, smtp, newsletter, bulk-mail) as both keywords and tags, every page. For each package it read the package metadata (downloads, stars, abandoned flag, licence, repository) and the release list (latest stable version, its date, releases in the last 12 months, required PHP version), then the security-advisories API. Requests went out at one every half second.

To check the data, we compared 30 rows (the 20 most downloaded and 10 picked at random) with live Packagist two days later. All 30 matched on abandoned flag and latest version, and every download count had only grown. The script, the full table and the hand-check are in [github.com/ScriptXeno/php-mail-packages](https://github.com/ScriptXeno/php-mail-packages).

## What the 1,827 packages look like

| Group | No release in 12 months | Last release over 2 years ago | Marked abandoned | Has a security advisory on record |
|---|---|---|---|---|
| Top 20 by downloads | 35% | 25% | 15% | 20% |
| Top 100 | 28% | 20% | 8% | 18% |
| Top 1,000 | 50% | 40% | 9.7% | 3.9% |
| All 1,827 | 48.7% | 35.7% | 6.9% | 2.2% |

Downloads are extremely concentrated: **the top 20 packages account for 83.7% of all downloads** in the set. Half of the top 1,000 haven't released anything in a year. In a niche this mature, that isn't always a problem, but it is when the package is your SMTP client.

Advisories cluster at the top because that's where researchers look. One known issue in a busy, maintained project you can update is better than zero reported issues in a package nobody has audited.

The minimum PHP version tells you how old the ecosystem is. Of the top 1,000 packages, 201 don't state one. The most common stated minimums are PHP 8.1 (134) and 8.2 (124), but 86 still declare PHP 5.3 or 5.4.

## The libraries that actually send mail

The top of the download chart isn't sending libraries. `egulias/email-validator` (881 million downloads) and `tijsverkoyen/css-to-inline-styles` (661 million) lead because Symfony Mailer and Laravel install them. The packages that open an SMTP connection or call a sending API are these:

| Package | Downloads, total | Downloads, last month | Releases in 12 months | Latest | Min PHP | Status |
|---|---|---|---|---|---|---|
| symfony/mailer | 548.3M | 38.1M | 46 | 8.2.2 | 8.4.1 (7.4: 8.2) | Active |
| swiftmailer/swiftmailer | 457.5M | 2.2M | 0 | 6.3.0 (Oct 2021) | 7.0 | **Abandoned** |
| phpmailer/phpmailer | 129.2M | 5.1M | 8 | 7.5.0 | 5.5 | Active |
| laminas/laminas-mail | 27.4M | 0.35M | 0 | 2.25.1 (Nov 2023) | 8.1 | **Abandoned** |
| zendframework/zend-mail | 14.1M | 0.05M | 0 | 2.10.0 (Jun 2018) | 5.6 | **Abandoned** |
| nette/mail | 11.2M | 0.26M | 8 | 4.2.4 | 8.2 | Active |

### Symfony Mailer

Symfony Mailer replaced SwiftMailer in the Symfony world in 2019, and Laravel switched to it in Laravel 9. It sends over SMTP, sendmail or a provider's HTTP API, chosen with one DSN string, so moving from SMTP to Postmark is a config change, not a code change. It also handles failover and round-robin transports and attachments, and works with Messenger for queued sending.

Branch choice matters. The 8.x releases need PHP 8.4.1 or newer. On PHP 8.2 or 8.3, require `symfony/mailer:^7.4`, the long-term-support branch, which got the same December fixes.

```php
<?php
// composer require symfony/mailer
require 'vendor/autoload.php';

use Symfony\Component\Mailer\Mailer;
use Symfony\Component\Mailer\Transport;
use Symfony\Component\Mime\Email;

$mailer = new Mailer(Transport::fromDsn('smtp://user:pass@smtp.example.com:587'));

$email = (new Email())
    ->from('hello@example.com')
    ->to('you@example.com')
    ->subject('Order received')
    ->text('Thanks, we got your order.')
    ->html('<p>Thanks, we got your order.</p>');

$mailer->send($email);
```

### PHPMailer

PHPMailer is the library to reach for when there's no framework: a contact form on shared hosting, a cron script, an old codebase. It's a single dependency, it still installs on very old PHP, and it handles SMTP authentication, TLS, attachments, embedded images and DKIM signing. It's LGPL-2.1, not MIT, which is fine to use from proprietary code but worth knowing.

```php
<?php
// composer require phpmailer/phpmailer
require 'vendor/autoload.php';

use PHPMailer\PHPMailer\PHPMailer;

$mail = new PHPMailer(true);           // true = throw exceptions on failure
$mail->isSMTP();
$mail->Host       = 'smtp.example.com';
$mail->SMTPAuth   = true;
$mail->Username   = 'user';
$mail->Password   = 'pass';
$mail->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;
$mail->Port       = 587;

$mail->setFrom('hello@example.com', 'Shop');
$mail->addAddress('you@example.com');
$mail->Subject = 'Order received';
$mail->isHTML(true);
$mail->Body    = '<p>Thanks, we got your order.</p>';
$mail->AltBody = 'Thanks, we got your order.';
$mail->send();
```

Both examples follow each project's own README. Keep credentials in environment variables, not in the file.

### The abandoned three

SwiftMailer's last release was 6.3.0 in October 2021, and its README points to Symfony Mailer. It still draws about 2.2 million downloads a month, almost certainly from old lock files and from frameworks pinned to old versions. Laminas Mail is marked abandoned too (last release November 2023), and Zend Mail's last release was in 2018. If any of the three is in your `composer.lock`, plan the move. For SwiftMailer it's mostly a rename, because Symfony Mailer was written by the same team to replace it.

## Provider SDK or a Symfony transport?

Every big sending provider ships a PHP SDK, and Symfony also maintains a small bridge package for each. Last month's downloads:

| Provider | Official SDK | SDK downloads, last month | Symfony bridge | Bridge downloads, last month |
|---|---|---|---|---|
| Mailgun | mailgun/mailgun-php | 0.94M | symfony/mailgun-mailer | 3.6M |
| Postmark | wildbit/postmark-php | 0.52M | symfony/postmark-mailer | 2.5M |
| SendGrid | sendgrid/sendgrid | 2.1M | symfony/sendgrid-mailer | 0.97M |
| Brevo | getbrevo/brevo-php | 0.49M | symfony/brevo-mailer | 0.62M |
| Resend | resend/resend-php | 3.2M | not in our data | |

The bridges win for Mailgun and Postmark, which fits how most PHP apps send mail: through the framework's mailer, with the provider as a swappable transport. Choose the SDK when you need what a transport doesn't cover, such as stored templates, contact lists, suppression management or event webhooks. Note that the SendGrid SDK hasn't released anything since February 2025.

Resend, Postmark and Brevo's SDKs didn't come up in the six search terms, so they aren't in the 1,827. We read their figures from Packagist directly on 22 December.

If you're sending newsletters or campaigns rather than transactional mail, a library is only part of the job; see our guides to [free bulk email senders](/posts/best-bulk-email-sender-free/), [open-source email marketing software](/posts/open-source-email-marketing-software/) and [self-hosted email servers](/posts/best-self-hosted-email-server/).

## Limits

- The set is whatever Packagist's search returns for six terms. It's broad, but not every mail-related package. Some well-known SDKs were missing, as noted above.
- "Advisory on record" counts every advisory ever published for a package, fixed or not. Read it as "people have looked", not "currently vulnerable".
- We didn't read GitHub archived status, and we didn't run the code examples. They follow each project's README.
- Download counts include CI and mirrors, so they measure installs, not users.

## FAQ

**Is PHP's built-in `mail()` function enough?** For a test, maybe. It hands the message to the server's local mail agent with no SMTP authentication, which most hosts and receiving servers treat poorly. Both libraries above can send through an authenticated SMTP server, which is what deliverability needs.

**Symfony Mailer or PHPMailer for Laravel?** Neither directly: Laravel's `Mail` facade already uses Symfony Mailer underneath. Configure a mailer in `config/mail.php`.

**Does PHPMailer support OAuth for Gmail and Microsoft 365?** Yes, through its OAuth support with a separate provider package. See the project's wiki.

**Is SwiftMailer still safe to use?** It gets no fixes. Its last release is from 2021, and three advisories are on record. Move to Symfony Mailer.

The full table, the script and the hand-check are at [github.com/ScriptXeno/php-mail-packages](https://github.com/ScriptXeno/php-mail-packages) (code MIT, data CC BY 4.0).
