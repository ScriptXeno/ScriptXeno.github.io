---
title: "npm vs PyPI: We Measured Every Package, Not Just the Top 15,000"
seo_title: "npm vs PyPI Statistics: Every Package Measured (4.7M npm, 931k PyPI)"
description: "A census of all 4.7 million live npm packages and 930,747 PyPI projects, compared with the 15,000 most-downloaded on each: maintainers, releases, provenance, types, licences and the 2026 flood of new packages."
author: oceanofanything
date: 2027-01-19 09:00:00 +0530
categories: [Developer Platforms]
tags: [npm, PyPI, python, node.js, open-source, supply chain security, original research]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-19-npm-vs-pypi-every-package-images@main/2027-01-19-npm-vs-pypi-every-package.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-19-npm-vs-pypi-every-package-images@main/thumb-800w.webp
  alt: "A flat iceberg: a small white tip labelled top 15,000 above the waterline and a large blue mass below reading 4.7 million npm, 930,747 PyPI, 85% one npm maintainer (46% in the top 15,000) and 7% npm provenance (37% in the top 15,000)"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
Most package-health numbers you read describe the popular end of a registry: the top 1,000, the top 10,000, the packages with the most downloads. That's where most installs happen, so it makes sense. But `npm install` and `pip install` will fetch anything, and the long tail is where a typo, an abandoned helper or a spam package comes from.

So I measured both ends. In December 2026 I pulled the metadata of every live package on npm (4.7 million) and every project on PyPI (930,747 with files), and compared them with the 15,000 most-downloaded packages on each registry, using the same measures.

> **In short:** the top 15,000 on each registry are far healthier than everything else. Across all of npm, 85% of packages have a single maintainer and 7% carry provenance; in npm's top 15,000 it's 46% and 37%. Across all of PyPI, 92% of projects have a single account and half haven't shipped a release in two years. Both registries are also taking in new packages at about twice their 2025 rate, and npm has replaced 163,799 packages with security placeholders.
{: .prompt-tip }

## What I measured

Two snapshots, both taken on 14 December 2026:

- **Every package.** The full name lists came from PyPI's [simple index](https://pypi.org/simple/) (966,756 names) and npm's [replication endpoint](https://replicate.npmjs.com/_all_docs) (4,728,229 names). For each name I fetched the registry's own JSON: PyPI's JSON API plus its Integrity API for attestations, and npm's full package document. PyPI took 14 to 17 December, npm 14 to 22 December, at a few requests a second.
- **The top 15,000.** PyPI's list is [hugovk's top-pypi-packages](https://hugovk.github.io/top-pypi-packages/) (30-day downloads, 1 December 2026). npm's comes from [packages.ecosyste.ms](https://packages.ecosyste.ms/registries/npmjs.org), sorted by last month's downloads. Known vulnerabilities come from PyPI's JSON API (fed by OSV) and, for npm's top list, from [OSV](https://osv.dev/).

"No release in two years" means the latest upload is older than 14 December 2024. "Single maintainer" on npm counts the package's maintainers list; "single account" on PyPI counts the roles on the project, so an organisation-owned project counts as more than one. Rows that came back as errors (9,843 on npm, 27,491 on PyPI) are left out of the percentages.

Then I checked the pipeline by hand: 20 random npm packages and 20 random PyPI projects, fetched again live and compared field by field. 39 of 40 matched exactly. The one difference was an npm package that had shipped a newer version after the snapshot.

## npm: the top 15,000 vs every package

| Measure | Top 15,000 | Every live package |
|---|---|---|
| No release in 2+ years | 30.8% | 62.3% |
| No release in 1+ year | 38.6% | 72.0% |
| Single maintainer | 45.7% | 85.2% |
| Provenance attestation on the latest version | 36.8% | 7.3% |
| Ships its own TypeScript types | 65.4% | 33.4% |
| ESM (`"type": "module"`) | 35.8% | 24.8% |
| Has an `exports` map | 50.2% | 19.9% |
| Install script (`preinstall`, `install`, `postinstall`) | 0.9% | 1.7% |
| Latest version deprecated | 3.5% | 3.2% |
| Zero dependencies | 38.5% | 39.8% |
| No licence | 0.3% | about 13% |
| Only one version ever published | not measured | 34.4% |

A few things stand out.

**Most of npm has one person behind it.** 85% of live packages list a single maintainer. That's the account a phished password or a leaked token would hand over. In the top 15,000 it's still almost half, so a single maintainer is normal, but in the long tail it's nearly universal.

**Provenance hasn't reached the long tail.** npm's [provenance statements](https://docs.npmjs.com/generating-provenance-statements/) link a published version to the CI run and source commit that built it. More than a third of the top 15,000 publish that way. Across the whole registry it's 7%.

**Install scripts are twice as common outside the top list** (1.7% vs 0.9%). They're the hook a lot of npm malware uses, because the script runs as soon as the package is installed.

**The licence gap is real but needs a footnote.** About 13% of live npm packages publish no licence string. I sampled 60 of them: 55 had no licence field at all, 2 had an empty string, and 3 used the old `licenses` array. The top-15,000 figure also accepted a normalised licence from ecosyste.ms, so the two columns aren't measured identically. The gap is still large.

Two numbers barely move. Deprecation (3.2% vs 3.5%) and zero-dependency packages (about 39% in both) look the same at the top and in the tail.

## PyPI: the top 15,000 vs every project

| Measure | Top 15,000 | Every project with files |
|---|---|---|
| No release in 2+ years | 24.1% | 49.0% |
| No release in 1+ year | 34.4% | 61.7% |
| Single account (one role on PyPI) | 60.7% | 91.9% |
| Owned by a PyPI organization | 11.9% | 2.0% |
| Provenance attestation on the latest release | 27.6% | 14.6% |
| Ships a wheel | 94.0% | 82.6% |
| Licence expression (PEP 639) | 28.5% | 16.5% |
| `requires_python` set | 79.7% | 68.2% |
| Version still 0.x | 36.8% | 66.2% |
| Classified `Typing :: Typed` | 9.6% | 5.5% |
| Latest version has a known vulnerability | 0.25% | 0.03% |
| Only one release ever | not measured | 29.3% |

**Half of PyPI is dormant.** 49% of projects haven't uploaded anything in two years, against 24% in the top 15,000. Two-thirds of all projects never left version 0.x.

**One account per project is the default.** 91.9% of projects have exactly one role on PyPI. [Organization accounts](https://blog.pypi.org/posts/2023-04-23-introducing-pypi-organizations/) cover 11.9% of the top 15,000 and only 2% of everything.

**Attestations depend on when you last released.** PyPI added [digital attestations](https://docs.pypi.org/attestations/) (PEP 740) in late 2024, and the standard GitHub publishing action creates them by default. A project that hasn't released since then can't have one. That's why the whole-registry figure is 14.6%: among the 482,247 projects with a release since 14 November 2024, it's 28.1%, slightly above the top 15,000.

**Fewer known vulnerabilities in the tail is not good news.** 0.03% of all projects have a known vulnerability in their latest version, a tenth of the top-15,000 rate. Almost nobody files advisories for packages nobody uses, so a clean record in the long tail mostly means nobody looked.

## Both registries doubled their intake in 2026

![Two line charts of new packages per month from January 2024 to November 2026. npm spikes to about 150,000 in May 2024 (tea.xyz token farming) and 113,000 in November 2025 (IndonesianFoods), then climbs from 47,000 in January 2026 to 127,000 in November 2026. PyPI stays near 7,000 a month through 2024, rises to about 10,000 in 2025 and reaches 26,796 in November 2026](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-19-npm-vs-pypi-every-package-images@main/chart.webp){: width="1200" height="700" }

Counting each live package by the month it was first published:

- **PyPI** gained 251,946 new projects between 1 January and 14 December 2026. The whole of 2025 brought 121,802, and 2024 brought 88,549. New projects per month went from about 7,000 in 2024 to 26,796 in November 2026.
- **npm** gained 1,043,727 new packages in the same period, against 463,979 still live from 2025 and 701,799 from 2024.

npm's two earlier spikes are spam campaigns that security firms documented at the time: the [tea.xyz token farming](https://www.sonatype.com/blog/devs-flood-npm-with-10000-packages-to-reward-themselves-with-tea-tokens) floods that started in 2024, and the [IndonesianFoods](https://snyk.io/blog/automated-package-publication-incident-indonesianfoods/) burst in November 2025. The 2026 rise is different. It's a steady climb month after month, and it happened on PyPI too, where spam campaigns have been far smaller.

Here's what a typical 2026 newcomer looks like:

| New in 2026 | npm | PyPI |
|---|---|---|
| Packages | 1,043,727 | 251,946 |
| Single maintainer or account | 88.5% | 95.9% |
| Only one version or release | 20.4% | 34.4% |
| Provenance attestation | 23.7% | 37.8% |
| No repository link (npm) | 27.5% | |
| `requires_python` set (PyPI) | | 97.0% |
| Licence expression, PEP 639 (PyPI) | | 44.2% |

So the 2026 packages are more modern on paper. More of them publish from CI with attestations, almost all PyPI newcomers declare `requires_python`, and nearly half use PEP 639 licence expressions. They're also almost all one-person projects, and a third of new PyPI projects have exactly one release.

I can't prove from metadata who or what wrote them. My reading is that AI coding agents have made "publish this as a package" a five-minute job: CI templates with trusted publishing come for free, and so does the boilerplate that sets every field. That's a guess, not a finding.

## npm's 163,799 security placeholders

When npm removes a malicious package, it often leaves a placeholder in its place, version `0.0.1-security`, so that nobody else can register the name. My census found 163,799 of them, 3.5% of everything live. One turned up in my random hand-check sample.

| Package first published | Security placeholders now |
|---|---|
| 2023 or earlier | 29,329 |
| 2024 | 31,800 |
| 2025 | 87,719 |
| 2026 (to 14 Dec) | 14,951 |

The 2025 count is the largest, which fits a year of big spam and worm campaigns. 2026 is lower, but takedowns lag behind publication, so that number will probably grow.

## How to check a package before you add it

None of this means "avoid the long tail". It means don't assume a package looks like the top 15,000 just because it's on npm or PyPI. Three checks take under a minute.

On npm, look at maintainers, the last publish date, provenance and install scripts in one call:

```bash
npm view some-package maintainers time.modified dist.attestations scripts --json
```

After installing, `npm audit signatures` verifies registry signatures and provenance for everything in your lockfile.

On PyPI, the JSON API shows the project's roles, its organisation and its release dates:

```bash
curl -s https://pypi.org/pypi/some-project/json | jq '{roles: .ownership.roles, org: .ownership.organization, version: .info.version, last: ([.releases[][].upload_time_iso_8601] | max)}'
```

The project page on pypi.org shows a "Verified details" section when the release has an attestation from a trusted publisher.

What to look for:

1. **One maintainer and no organisation** is fine for a small helper. For something that runs in production or in CI, prefer a package with at least two people who can publish.
2. **No release in two years** isn't automatically bad, since finished libraries exist. Check whether issues get answers.
3. **An install script, no repository link and one version ever** together are a common profile of malicious npm packages. Read the script before installing.

## Data and method

The aggregated results, the SQL and the collectors are on GitHub at [ScriptXeno/registry-census](https://github.com/ScriptXeno/registry-census). The per-package records are plain registry metadata (names, dates, counts and flags, no maintainer names or emails). Numbers are from the 14 December 2026 snapshot. Registries change every minute, so expect small differences if you re-run it.

I plan to repeat the census every quarter, so the 2026 intake and the placeholder count can be followed over time.
