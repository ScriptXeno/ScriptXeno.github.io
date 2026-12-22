---
title: "DMARC Adoption in 2026: We Checked the Top 1 Million Domains"
seo_title: "DMARC Adoption Statistics: Top 1 Million Domains Checked"
description: "Half of the top million domains have no usable DMARC policy and only a quarter ask for forged mail to be stopped. 10,456 still rely on pct, a tag RFC 9989 removed."
author: oceanofanything
date: 2027-02-02 09:00:00 +0530
categories: [Email Marketing]
tags: [email security, cybersecurity, original research]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-02-dmarc-adoption-top-1-million-domains-images@main/2027-02-02-dmarc-adoption-top-1-million-domains.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-02-dmarc-adoption-top-1-million-domains-images@main/thumb-800w.webp
  alt: "Eight burglar alarm positions on a green brick wall: four are empty and labelled no usable policy, two have cut cables and are labelled p=none, one glows amber for quarantine and one glows red for reject"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: email-outreach
---
DMARC is the DNS record that tells other mail servers what to do with mail that uses your domain but fails the checks. It only stops forged mail if you ask it to. So I counted who asks.

In December 2026 I read the SPF, DMARC and mail records of the one million most popular domains on the web and got a usable answer for 975,320 of them.

> **In short:** 12.5% of the top million domains publish `p=reject` and 12.8% publish `p=quarantine`. Another 24.6% publish `p=none`, which asks receivers to do nothing, and nearly half of those don't collect reports either. The other half of the list has no usable DMARC policy at all. And 10,456 domains limit their policy with `pct`, a tag that the current DMARC standard has removed.
{: .prompt-tip }

## DMARC policy by popularity

![Four stacked bars of DMARC policy. Top 1,000: 44.2% reject, 18.2% quarantine, 11.4% none, 26.2% no usable record. Top 10,000: 32.5, 19.8, 16.2 and 31.5. Top 100,000: 22.8, 17.7, 21.0 and 38.5. Top 1 million: 12.5, 12.8, 24.6 and 50.1](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-02-dmarc-adoption-top-1-million-domains-images@main/chart.webp){: width="1200" height="620" }

The bigger the site, the stricter the policy. In the top 1,000, 62% of domains quarantine or reject. Across the million it's 25%.

| Record | Top 1,000 | Top 10,000 | Top 100,000 | Top 1 million |
|---|---|---|---|---|
| SPF | 76.8% | 75.7% | 71.9% | 63.8% |
| DMARC, any | 73.9% | 68.8% | 61.9% | 50.4% |
| DMARC reports (`rua`) | 68.5% | 59.4% | 49.2% | 33.0% |
| MTA-STS | 3.9% | 3.1% | 2.3% | 1.1% |
| TLS-RPT | 4.4% | 3.6% | 2.7% | 1.4% |

The tiers are cumulative, so the top 10,000 includes the top 1,000. "DMARC, any" counts 3,656 domains that publish more than one DMARC record. Receivers have to discard those, so the chart counts them as having no usable record.

A third of the list has no mail server (no MX record). Among the 655,677 domains that do receive mail, 70.6% have a DMARC record and 34.6% enforce one.

## 10,456 domains depend on a tag that no longer exists

DMARC got a new standard in May 2026. [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html) replaced RFC 7489, and one of the things it dropped is `pct`.

`pct` was the slow-rollout setting. `p=reject; pct=10` meant "reject 10% of the mail that fails". The RFC explains in [Appendix A.6](https://www.rfc-editor.org/rfc/rfc9989.html#appendix-A.6) that receivers never applied it accurately, except at 0 and 100. It also says that unknown tags must be ignored.

Put those together and a receiver that follows the new standard sees `p=reject; pct=10` as plain `p=reject`. The policy covers all failing mail, not a tenth of it.

I found 10,456 domains with a quarantine or reject policy and a `pct` below 100. That's 4.2% of all domains that enforce DMARC.

| Setting | Domains |
|---|---|
| `p=quarantine` with `pct` under 100 | 8,716 |
| `p=reject` with `pct` under 100 | 1,740 |
| Of both, `pct=0` | 427 |
| Of both, no `rua` address, so no reports | 1,237 |

The 427 domains at `pct=0` have the most to lose. They were asking receivers not to apply the policy yet, and can now get all of it. The 1,237 without a report address won't see it in any report.

I can't tell from DNS which receivers have switched to the new rules. If your record has a `pct` in it, don't wait to find out. The replacement is `t=y`, a test flag that asks receivers to apply the policy one level lower: reject becomes quarantine, and quarantine becomes none.

## Half of all p=none records watch nothing

`p=none` is meant as a first step. You ask for no action, collect reports, find the services that send mail as you, fix them, then tighten the policy.

That only works with a report address. Of the 239,986 domains at `p=none`, 115,608 (48%) have no `rua` tag. The RFC says receivers must not send aggregate reports when it's missing. So those records block nothing and tell the owner nothing.

There's a likely reason. [Google](https://support.google.com/a/answer/81126) requires a DMARC record from anyone who sends more than 5,000 messages a day to Gmail, and says the policy can be `none`. A bare `v=DMARC1; p=none` is the shortest way to tick that box. It satisfies the rule, but it isn't protection.

## Other gaps in the policies

**Subdomains left open.** 17,336 domains enforce DMARC on the main domain but set `sp=none`, which exempts their existing subdomains. That's 7% of enforcing domains. Some do it on purpose during a rollout.

**Enforcing without reports.** One in five enforcing domains (20.3%) has no `rua` address. If one of their own services starts failing the checks, its mail gets quarantined or rejected and no report tells them.

**SPF without DMARC.** 154,905 domains have SPF and no DMARC, a quarter of everyone with SPF. SPF checks the hidden envelope sender. The From address that people see can still be forged.

**Domains that receive no mail.** 319,643 domains have no MX record, and 88% of those have neither SPF nor DMARC. They can still be put in a From line. Many are CDN or service domains that nobody would expect mail from, but the fix is two DNS records.

## Microsoft 365 domains do better than Google Workspace

I grouped the domains with a mail server by who hosts it, judged by the MX record.

| Mail host | Domains | SPF | DMARC, any | Quarantine or reject |
|---|---|---|---|---|
| Microsoft | 115,758 | 99.2% | 86.3% | 49.9% |
| Google | 148,868 | 88.3% | 78.7% | 35.9% |
| Everyone else | 387,649 | 89.2% | 62.8% | 29.3% |

This shows who picks each provider as much as what the provider does, so I wouldn't read it as a reason to switch. A mail filter in front of Microsoft or Google also lands in "everyone else", because the MX record points to the filter.

## Country and domain endings

Among the 25 most common endings on the list, `.au` is far ahead: 80.1% have DMARC and 26.0% reject. Near the bottom, `.cn` has 15.3% with DMARC.

`.jp` is the odd one. 60.5% have a record, well above average, but only 6.0% reject and 45.8% sit at `p=none`.

| Ending | DMARC, any | `p=none` | `p=reject` |
|---|---|---|---|
| .au | 80.1% | 35.3% | 26.0% |
| .fr | 69.2% | 37.2% | 16.1% |
| .de | 60.3% | 28.9% | 16.3% |
| .jp | 60.5% | 45.8% | 6.0% |
| .in | 53.9% | 24.4% | 14.2% |
| .com | 51.6% | 25.1% | 12.9% |
| .uk | 31.9% | 14.9% | 8.8% |
| .cn | 15.3% | 6.6% | 3.7% |

Compare these with care. Only 37.7% of the `.uk` domains on the list have a mail server, against 89.0% of `.au`, and domains without mail rarely publish DMARC.

## How to check and fix your own domain

Read your records first. On Linux or macOS:

```bash
dig +short TXT _dmarc.example.com
dig +short TXT example.com | grep spf1
```

On Windows:

```powershell
Resolve-DnsName -Type TXT _dmarc.example.com
```

Then go through these in order:

1. **No record.** Start with `p=none` and a report address you actually read: `v=DMARC1; p=none; rua=mailto:dmarc@example.com`.
2. **`p=none` without `rua`.** Add the address. Without it you can't move on safely.
3. **Reports look clean.** Every service that sends as you passes with SPF or DKIM on your own domain. Move to `p=quarantine`, then `p=reject`.
4. **`pct` in the record.** Remove it. If you aren't ready for full enforcement, use `t=y` or go back a step, for example from `p=reject; pct=10` to `p=quarantine`.
5. **Two DMARC records.** Delete one. Receivers discard both.
6. **A domain that never sends mail.** Publish `v=spf1 -all` on the domain and `v=DMARC1; p=reject` at `_dmarc`.

Support for `t=y` depends on the receiver having moved to the new standard, so a softer `p` value is the safer way to test today.

If you run your own mail server, our [self-hosted email server guide](/posts/best-self-hosted-email-server/) covers the rest of the DNS setup. If you send newsletters, start with the [free bulk email senders](/posts/best-bulk-email-sender-free/) and set DMARC up before the first campaign.

## How this compares with other counts

Two other 2026 counts land close to mine:

- An [Internet Society Pulse article](https://pulse.internetsociety.org/en/blog/two-providers-a-stubborn-plateau-and-a-very-long-tail-email-in-the-tranco-top-1m/) used a July snapshot of the same kind of list. It found 458,467 domains with DMARC, of which 46.9% enforce it at `pct=100`. My figure on that definition is 48.1%.
- [EasyDMARC](https://easydmarc.com/blog/dmarc-adoption-report-2026/) looked at 1.8 million domains in early 2026. It reports 52.1% with DMARC, 29.2% at `p=none` and 22.9% enforcing.

The lists and methods differ, so don't read the gaps as growth.

## Data and method

- **List:** the [Tranco list 29479](https://tranco-list.eu/list/29479), one million domains ranked by popularity over 30 days, ending 19 December 2026 ([Le Pochat et al., NDSS 2019](https://tranco-list.eu/)).
- **Reading:** DNS only, through public resolvers, 20 to 22 December 2026. No mail was sent and no mail server was contacted.
- **Left out:** 16,289 domains that no longer exist and 8,297 whose name servers didn't give a readable answer.
- **Check:** I looked up 60 domains again directly, 40 at random and 20 with a low `pct`. All 60 matched on SPF, DMARC, policy and `pct`.
- **DKIM:** it can't be counted this way, because each sender picks the key's name and nothing lists them. On the top 10,000 I tried 24 common names and found a key on 69.1% of domains with a mail server. The true share is higher.

A record in DNS shows what a domain asks for. It doesn't show that its mail passes, or that receivers do as asked.

The totals, confidence intervals and scripts are on GitHub at [ScriptXeno/dmarc-census-top-1m](https://github.com/ScriptXeno/dmarc-census-top-1m). I don't publish which domains are unprotected.

## FAQ

### What percentage of domains use DMARC?

In December 2026, 50.4% of the top million domains had a DMARC record. Among those with a mail server it was 70.6%.

### What percentage of domains use p=reject?

12.5% of the top million, 22.8% of the top 100,000 and 44.2% of the top 1,000.

### Is p=none enough for Gmail?

For the bulk sender rule, yes. Google asks for a DMARC record and accepts `none`. It won't stop anyone from forging your domain.

### Is the pct tag still valid in DMARC?

It isn't part of the current standard, RFC 9989, which lists it as historic. Receivers that follow it ignore the tag and apply your policy to all failing mail.
