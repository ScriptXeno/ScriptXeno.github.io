---
title: "Zstd vs Brotli vs Gzip: I Compressed 2,000 Real Homepages"
description: "Zstd vs Brotli vs gzip on 2,000 small-business homepages: Zstandard 3 compressed 5x faster than gzip 6, Brotli 5 made pages 10% smaller. Full data."
author: oceanofanything
date: 2027-01-13 09:00:00 +0530
categories: [Self-Hosting, Developer Platforms]
tags: [zstd, brotli, gzip, http compression, web performance, nginx, caddy, benchmark, self-hosted, devops, linux server]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-13-zstd-vs-brotli-vs-gzip-images@main/2027-01-13-zstd-vs-brotli-vs-gzip.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-13-zstd-vs-brotli-vs-gzip-images@main/thumb-800w.webp
  alt: "Three suitcases sized by median compressed page, with luggage tags: gzip 6 at 52 MB/s and 20.5 KB, Brotli 5 at 51 MB/s and 18.4 KB, zstd 3 at 277 MB/s and 21.1 KB"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: self-hosted-automation
---

For HTML that your server compresses on every request, Zstandard level 3 is the fast choice: on 2,000 real small-business homepages it compressed about 5 times faster than gzip 6 or Brotli 5 and decompressed 2 to 3 times faster. Brotli 5 is the small choice: at the same speed as gzip 6 it made the median page 10% smaller. For files you compress once at build time, Brotli 11 made the smallest pages of anything a browser can read, but it took 560 times longer than Zstandard 3 to do it.

I tested gzip, libdeflate, Brotli, Zstandard, LZ4, bzip2 and xz at 50 settings on three kinds of data, three rounds each, and decompressed every output to check it matched. The script and every result are public in [ScriptXeno/compression-benchmark](https://github.com/ScriptXeno/compression-benchmark), so you can run the same test on your own pages. More server builds are on the [self-hosted automation hub](/self-hosted-automation/).

## TL;DR

- **Serving gzip only?** Switch on Brotli at level 4 or 5. Brotli 5 compressed as fast as gzip 6 (51 vs 52 MB/s) and cut total bytes by 17%.
- **Running nginx's stock gzip?** Its default is level 1. On these pages gzip 1 output was 19% bigger than gzip 6.
- **Want the lowest CPU per request?** Zstandard 3: 277 MB/s against 52 for gzip 6. On the median page it is not smaller than gzip, though (21.1 vs 20.5 KB). Its win is speed.
- **Pre-compressing static files?** Brotli 11 for browsers (16.5 KB median), plus a gzip fallback. Never use Brotli 11 on the fly: it took 0.44 s of CPU for an average page.
- **Dictionaries work.** A Zstandard dictionary trained on *other* sites made level 3 pages 12% smaller, level with Brotli 5, at over 4 times Brotli 5's speed.
- **Decompression doesn't matter for browsers.** Everything a browser supports decompressed at over 400 MB/s, well under a millisecond for a typical page.

## What I tested

The main data is **2,000 small-business homepages**, 430 MB in all, median 108 KB. I picked them at random from one crawl batch of an industries study I ran (20,000 sites fetched on 4 and 5 December 2026), keeping only HTML answers between 1 KB and 5 MB and dropping exact duplicates. Each page was compressed on its own, the way a web server handles a request. These are small-business sites, so this is not a sample of the whole web: fewer giant JavaScript apps, more themes and page builders.

Two more data sets show how much the answer depends on the data: 100 MB of JSON lines (package metadata from a PyPI census), and a 27 MB tar of Python source files.

Each test ran in its own process and timed the thread's CPU time. Every setting ran three times, the second and third rounds in random order, and I report the fastest. The rest of the method and its limits are [at the end](#method-and-limits).

## Results for web pages

Sizes are exact. Speeds are megabytes of input per second on one thread of an old laptop processor, so compare them with each other, not with your server.

| Codec and level | Total ratio | Median page | Compress | Decompress | Browsers can read it |
|---|---|---|---|---|---|
| No compression | 1.00 | 108.2 KB | | | |
| LZ4 1 | 3.54 | 31.5 KB | 310 MB/s | 1,335 MB/s | No |
| gzip 1 | 4.48 | 24.5 KB | 115 MB/s | 367 MB/s | Yes |
| gzip 6 | 5.33 | 20.5 KB | 52 MB/s | 421 MB/s | Yes |
| gzip 9 | 5.37 | 20.2 KB | 33 MB/s | 419 MB/s | Yes |
| libdeflate 12 (gzip format) | 5.58 | 19.6 KB | 3.5 MB/s | 985 MB/s | Yes |
| Zstandard 3 | 5.70 | 21.1 KB | 277 MB/s | 1,121 MB/s | Most |
| Zstandard 19 | 6.60 | 18.4 KB | 1.1 MB/s | 1,062 MB/s | Most |
| Brotli 4 | 5.98 | 19.8 KB | 86 MB/s | 531 MB/s | Yes |
| Brotli 5 | 6.42 | 18.4 KB | 51 MB/s | 514 MB/s | Yes |
| Brotli 11 | 7.16 | 16.5 KB | 0.5 MB/s | 450 MB/s | Yes |
| bzip2 9 | 5.99 | 19.7 KB | 11 MB/s | 43 MB/s | No |
| xz 9 | 6.79 | 17.8 KB | 2.1 MB/s | 63 MB/s | No |
| Zstandard 3 with dictionary | 6.07 | 18.6 KB | 227 MB/s | 1,097 MB/s | Chrome, Edge (see below) |
| Zstandard 19 with dictionary | 7.25 | 15.5 KB | 2.2 MB/s | 1,097 MB/s | Chrome, Edge (see below) |

"Total ratio" divides all 430 MB by everything that came out, so big pages count for more. "Median page" is the middle compressed page, which is closer to what a typical visitor downloads. The two can disagree, and on Zstandard 3 they do.

![Chart of median compressed page size against compression speed. Brotli 5 sits at 18.4 KB and 51 MB/s, gzip 6 at 20.5 KB and 52 MB/s, Zstandard 3 at 21.1 KB and 277 MB/s, Zstandard 3 with a dictionary at 18.6 KB and 227 MB/s, Brotli 11 at 16.5 KB and 0.5 MB/s](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-13-zstd-vs-brotli-vs-gzip-images@main/chart.webp){: width="1200" height="700" }
*Smaller and faster is the top right. Each dot is one codec and level on the same 2,000 pages.*

## Five things the numbers say

### 1. Zstandard is the fast one, not the small one

Zstandard 3 compressed the 430 MB of pages in 1.56 s. gzip 6 took 8.32 s and Brotli 5 took 8.40 s. That is about 5 times faster, the clearest gap in the whole test, and it held in every round. Decompression was 2 to 3 times faster too.

On size, though, it's close. Zstandard 3's total ratio beat gzip 6 (5.70 vs 5.33) because it does better on big pages, but on the median page it came out slightly larger (21.1 vs 20.5 KB). If you read that Zstandard makes pages smaller than gzip, that's true in total and not for a typical page. What you get from it is CPU time back: 0.8 ms per average page against 4.2 ms for gzip 6.

That matters on a busy server, a small VPS or a Raspberry Pi-class box. On a quiet site you won't notice 4 ms.

### 2. If you only serve gzip, Brotli 5 is free size

Brotli 5 and gzip 6 compressed at the same speed: 51.2 and 51.7 MB/s, closer than the noise between my rounds. Brotli's median page was 18.4 KB against 20.5, and its total output was 17% smaller. Every current browser asks for Brotli over HTTPS, so there's no reason to leave a site on gzip alone.

Brotli 4 is a good pick if CPU is tight: 86 MB/s and a 19.8 KB median, still smaller than zlib's gzip at any level.

### 3. gzip level 1 costs you a fifth, level 9 buys almost nothing

nginx's `gzip_comp_level` defaults to 1. On these pages gzip 1 made a 24.5 KB median page and 19% more bytes in total than gzip 6. Unless your server is short of CPU, raise it to 5 or 6.

Going the other way, gzip 9 saved 0.3 KB on the median page (1.5%) and ran at 33 MB/s against 52 in my runs. That's a poor trade for a request path. If you need the smallest gzip file for clients without Brotli, pre-compress with libdeflate at level 12 instead: still standard gzip, 19.6 KB median, 4% smaller than gzip 6.

### 4. The highest levels are for build time only

Brotli 11 made the smallest browser-readable pages: 16.5 KB median, a total ratio of 7.16. It took 872 seconds to do the 430 MB, against Zstandard 3's 1.56 seconds. Per page that's about 0.44 s of CPU for an average page and around 0.2 s for the median one: fine once at deploy time, far too slow per request.

Zstandard 19 got to 18.4 KB, the same as Brotli 5, at 1.1 MB/s. For web pages that's the worst of both: Brotli 5 gets the same size 46 times faster. Zstandard's high levels make more sense for data that is compressed once and read many times, where its fast decompression pays off.

### 5. A dictionary closes the gap

Small pages compress badly because each one starts from nothing, and most of a small-business homepage is the same theme markup as a thousand others. A dictionary gives the compressor that shared markup in advance.

I trained a 110 KB Zstandard dictionary on 1,000 *different* homepages from the same crawl, not the ones being tested. With it, Zstandard 3's median page dropped from 21.1 to 18.6 KB (12% smaller), level with Brotli 5, while still compressing at 227 MB/s, over 4 times Brotli 5's speed. At level 19 it reached 15.5 KB, smaller than Brotli 11.

Browsers can use this now. [Compression Dictionary Transport](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport) is a standard ([RFC 9842](https://datatracker.ietf.org/doc/html/rfc9842)) that Chrome and Edge ship from version 130. The browser keeps a file you mark as a dictionary and announces it on later requests, and the server answers with `dcz` (Zstandard) or `dcb` (Brotli) content compressed against it. A dictionary built from your own site's pages would likely do better than mine, which came from strangers' sites, but I didn't test that. Firefox and Safari don't support it yet, so you still serve normal Brotli or gzip to them.

## Which browsers can read what

| Encoding | Chrome and Edge | Firefox | Safari |
|---|---|---|---|
| gzip | Yes | Yes | Yes |
| Brotli (`br`) | Yes | Yes | Yes |
| Zstandard (`zstd`) | 123 and later | 126 and later | 26 and later (macOS needs 26.3) |
| Dictionaries (`dcz`, `dcb`) | 130 and later | No | No |

Source: [caniuse](https://caniuse.com/zstd) and [Chrome's write-up](https://developer.chrome.com/blog/search-compression-dictionaries), checked 18 December 2026. Samsung Internet doesn't list Zstandard. Browsers only ask for Brotli and Zstandard over HTTPS, so keep gzip as the fallback. Your server picks from what the browser lists in `Accept-Encoding`, so offering Zstandard never breaks an older browser.

## What to set

**nginx.** gzip is built in; Brotli comes from the [ngx_brotli](https://github.com/google/ngx_brotli) module and Zstandard from a [third-party module](https://github.com/tokers/zstd-nginx-module) whose own page still calls it experimental. A safe set for dynamic HTML:

```nginx
gzip on;
gzip_comp_level 5;          # default is 1
gzip_types text/css application/javascript application/json image/svg+xml;
brotli on;
brotli_comp_level 5;        # ngx_brotli's default is 6
brotli_types text/css application/javascript application/json image/svg+xml;
brotli_static on;           # serve .br files you built with level 11
gzip_static on;
```

`text/html` is always compressed once gzip is on, so it isn't listed.

**Caddy.** Zstandard and gzip are built in; Brotli needs a plugin such as [caddy-cbrotli](https://github.com/dunglas/caddy-cbrotli). `encode zstd gzip` covers most visitors, and `file_server { precompressed br gzip }` serves files you compressed at build time.

**Static sites.** Compress once at deploy: `brotli -q 11` and `gzip -9` (or libdeflate's `libdeflate-gzip -12`) on every HTML, CSS, JS and SVG file, then let the server pick. GitHub Pages and most CDNs do their own compression, so check what they send before adding a build step: `curl -sI -H 'Accept-Encoding: br, zstd, gzip' https://your-site/ | grep -i content-encoding`.

## Beyond web pages: JSON and code

The best codec depends on the data. On the other two sets:

| Codec and level | JSON ratio | JSON compress | Code ratio | Code compress |
|---|---|---|---|---|
| LZ4 1 | 5.00 | 679 MB/s | 3.19 | 471 MB/s |
| gzip 6 | 8.26 | 66 MB/s | 5.06 | 21 MB/s |
| Zstandard 3 | 7.63 | 341 MB/s | 5.24 | 245 MB/s |
| Brotli 5 | 9.27 | 51 MB/s | 6.07 | 32 MB/s |
| Zstandard 19 | 10.78 | 0.7 MB/s | 7.10 | 2.7 MB/s |
| Brotli 11 | 11.24 | 0.4 MB/s | 7.18 | 0.6 MB/s |
| xz 9 | 10.91 | 1.6 MB/s | 7.31 | 2.6 MB/s |
| bzip2 9 | **12.70** | 3.5 MB/s | 6.57 | 14 MB/s |

- **bzip2 won on JSON,** and only there. On repetitive records its block sorting beat everything, Brotli 11 included. It decompresses slowly (29 MB/s), so it suits archives you rarely open.
- **For code archives, xz 9 and Zstandard 19 came within 3% on size,** but Zstandard decompressed the tar 6 times faster (930 vs 154 MB/s). That trade is why Arch, Fedora and Ubuntu moved their packages to Zstandard.
- **For logs, caches and anything compressed constantly,** Zstandard at low levels or LZ4. LZ4 was the fastest everywhere, and the largest.

## Run it on your own pages

The script is one Python file with no dependencies beyond the system's compression libraries. It runs on Linux:

```bash
git clone https://github.com/ScriptXeno/compression-benchmark && cd compression-benchmark
mkdir -p data/pages && cp /path/to/your/html/* data/pages/   # one file per page
python3 bench.py prepare    # code tar from your Python install; a dictionary if data/train/ has other pages
python3 bench.py all        # writes results.jsonl, one line per codec and level
```

On Debian or Ubuntu, `apt install libzstd1 libbrotli1 liblz4-1 libdeflate0` covers the libraries. For the JSON test, put any JSON-lines file at `data/json`; tests whose data is missing are skipped. My results for all 145 tests, and both repeat rounds, are in the repo as JSON lines. The pages themselves aren't: I don't publish the sites from my studies.

## Method and limits

- **Machine:** one Intel i7-4600U laptop (2013, 2.1 GHz) running Debian 13, one thread per test. Other jobs shared the processor, so a round could be slow for reasons that had nothing to do with the codec. Across the three rounds, the slowest time for a setting was a median of 1.9 times its fastest. I report the fastest and only treat a speed difference as real when it's over about 2 times. gzip 6 against Brotli 5 is a tie; Zstandard 3 against both is not.
- **Timing:** CPU time of the compressing thread, best of three passes inside each run, one process per test. Settings slower than 15 minutes ran one pass.
- **Correctness:** every output was decompressed and compared with the input. All 435 runs matched, and the sizes from rounds 2 and 3 matched round 1 exactly.
- **Versions:** Python 3.13.5, zlib 1.3.1, libdeflate 1.23, Brotli 1.1.0 (window 22), Zstandard 1.5.7, LZ4 1.10.0, liblzma 5.8.1, bzip2 1.0.8, called through ctypes or Python's own modules.
- **Data:** small-business homepages, not a cross-section of the web. Sites heavy on JavaScript bundles may show different gaps. The test ran on 17 and 18 December 2026.
- **Not measured:** memory, multi-threaded modes, streaming with flushes as servers do for long responses, and hardware compression offload.

## FAQ

### Is zstd better than Brotli for websites?

It's faster, not smaller. On these homepages Zstandard 3 compressed about 5 times faster than Brotli 5, but Brotli 5 made the median page 13% smaller (18.4 vs 21.1 KB). Choose Zstandard when CPU per request matters, and Brotli when bytes over the wire matter more. Offering both is fine: the browser says what it accepts.

### What Brotli level should I use for dynamic pages?

4 or 5. Level 5 matched gzip 6's speed with 10% smaller pages. Above 5 the size barely improves (Brotli 9 reached 18.1 KB) while compression gets several times slower, and level 10 and 11 are far too slow for requests.

### Is gzip still worth serving?

Yes, as the fallback. Every client reads it, including old browsers, scripts and some bots. Set it to level 5 or 6, not nginx's default of 1.

### Does decompression speed affect page load?

Not noticeably. gzip, Brotli and Zstandard all decompressed at over 400 MB/s here, so a 100 KB page decompresses in about a quarter of a millisecond. The bytes saved on the network count for far more than the decompressor.

### Should I use the Zstandard dictionary from this test?

No. Train one on your own pages with `zstd --train`. Mine was built from other businesses' sites and is only there to show how much a dictionary can do.
