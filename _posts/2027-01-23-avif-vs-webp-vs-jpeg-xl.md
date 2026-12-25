---
title: "AVIF vs WebP vs JPEG XL: 4,550 Encodes, Matched for Quality"
seo_title: "AVIF vs WebP vs JPEG XL: 65 Photos Benchmarked"
description: "At the same measured quality as JPEG 80, WebP saves 6%, AVIF 21% and JPEG XL 26%. Includes matching quality settings, encoding times and browser support."
author: oceanofanything
date: 2027-01-23 09:00:00 +0530
categories: [Developer Platforms]
tags: [original research, open-source, developer productivity]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-23-avif-vs-webp-vs-jpeg-xl-images@main/2027-01-23-avif-vs-webp-vs-jpeg-xl.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-23-avif-vs-webp-vs-jpeg-xl-images@main/thumb-800w.webp
  alt: "Four dachshunds, each as long as a file size: JPEG 100, WebP 94, AVIF 79 and JPEG XL 74, for the same photo at the same measured quality"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
Most comparisons of image formats save the same photo at "quality 80" in each one and compare the sizes. That doesn't work, because 80 means something different in every encoder. In my test, AVIF at 80 scored clearly better than JPEG at 80, and WebP at 80 scored worse.

So I compressed 65 photos at ten quality settings in seven encoder setups, scored all 4,550 results against the originals, and compared sizes only where the scores matched.

> **In short:** at the same measured quality as a JPEG saved at 80, WebP is 6% smaller, AVIF 21% and JPEG XL 26%, using each encoder's normal speed. For photos on a website today, use AVIF with a JPEG fallback. Add JPEG XL if a script makes your images. WebP saves so little that 17 of the 65 photos came out bigger than the JPEG.
{: .prompt-tip }

## File size at the same quality

![Line chart of file size compared with a JPEG of the same score. WebP rises from 89% at JPEG 60 to 97% at JPEG 90, AVIF from 74% to 83%, and JPEG XL from 69% to 74%](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-23-avif-vs-webp-vs-jpeg-xl-images@main/chart.webp){: width="1200" height="600" }

These are median sizes, where the matching JPEG is 100:

| Format and setting | JPEG 60 | JPEG 75 | JPEG 80 | JPEG 85 | JPEG 90 |
|---|---|---|---|---|---|
| WebP, default | 89 | 92 | 94 | 96 | 97 |
| WebP, slowest | 85 | 88 | 89 | 91 | 94 |
| AVIF, default | 74 | 77 | 79 | 81 | 83 |
| AVIF, slow | 66 | 69 | 70 | 70 | 72 |
| JPEG XL, default | 69 | 73 | 74 | 74 | 74 |
| JPEG XL, slow | 68 | 70 | 71 | 72 | 73 |

The higher the quality, the less WebP helps. At JPEG 90 quality, 28 of the 63 photos I could match were bigger as WebP. JPEG XL never lost to JPEG on any photo at any of these levels.

AVIF and JPEG XL are closer than the table suggests when quality is low. At a score of 50, which the measure's authors call medium quality, JPEG XL was only 2% smaller, and AVIF won on 17 of the 42 photos I could compare. At a score of 80 the gap was 6%.

## Which quality number to use

If you know what JPEG setting you'd use, this table gives the number that scored the same. Each one is the middle of 65 photos.

| JPEG (`cjpeg`) | WebP (`cwebp`) | AVIF (`avifenc`) | JPEG XL (`cjxl`) |
|---|---|---|---|
| 60 | 72 | 52 | 66 |
| 75 | 82 | 60 | 77 |
| 80 | 85 | 66 | 81 |
| 85 | 87 | 73 | 84 |
| 90 | 91 | 80 | 88 |

Photos vary. To match JPEG 80, most needed between 58 and 73 in AVIF, and between 79 and 88 in WebP. If you only want one number each, start with **WebP 85, AVIF 66 or JPEG XL 81**, then look at your worst photo.

```bash
cwebp -q 85 photo.png -o photo.webp
avifenc -s 6 -q 66 photo.png photo.avif
cjxl -q 81 photo.png photo.jxl
```

The numbers belong to these tools. An image plugin or a design app may use its own scale.

## Encoding time

This is processor time for one megapixel, on one thread of a 2013 laptop chip (Intel i7-4600U). A new computer is much faster, but the gaps between formats should look similar.

| Setting | Seconds per megapixel | Compared with JPEG |
|---|---|---|
| JPEG | 0.05 | 1x |
| WebP, default | 0.27 | 6x |
| WebP, slowest | 0.57 | 12x |
| JPEG XL, default | 1.79 | 38x |
| AVIF, default | 1.83 | 38x |
| JPEG XL, slow | 7.58 | 160x |
| AVIF, slow | 39.93 | 840x |

At default speed, JPEG XL and AVIF take the same time, and JPEG XL makes the smaller file. Slow AVIF is the smallest of all, but at about a minute for a 1.5-megapixel photo here. That can be fine for a picture you save once and serve for years. It isn't for photos people upload.

I'm leaving out decoding times. My tools wrote every decoded photo to disk in a different way, so those numbers would mostly compare file writing.

## Can browsers show it?

Figures from caniuse, based on November 2026 usage:

| Format | Browsers that can show it | Notes |
|---|---|---|
| WebP | [97.3%](https://caniuse.com/webp) | |
| AVIF | [96.6%](https://caniuse.com/avif) | Safari from 16.4, Edge from 121 |
| JPEG XL | [77.7%](https://caniuse.com/jpegxl) | 15.2 points of that is Safari's partial support. No Edge |

JPEG XL is the one that changed. Chrome [supports it from version 155](https://developer.chrome.com/blog/jpeg-xl-in-chrome), announced in October 2026. Caniuse lists Firefox from 158, and [Safari has had it since 17.0](https://webkit.org/blog/14445/webkit-features-in-safari-17-0/). More than one visitor in five still can't see it, so it needs a fallback.

The browser takes the first line it understands:

```html
<picture>
  <source srcset="photo.jxl" type="image/jxl">
  <source srcset="photo.avif" type="image/avif">
  <img src="photo.jpg" width="1200" height="800" alt="What the photo shows">
</picture>
```

## What I'd do

- **A normal website or blog:** AVIF plus a JPEG fallback. You get most of the saving with two files for each photo.
- **A site with a build step or an image server:** add JPEG XL in front. It costs disk space and one line of HTML.
- **You already serve WebP:** no hurry. Moving from WebP to AVIF saves roughly another 15% on photos, so do it when you next redo the images.
- **People upload photos:** default speed only. Slow AVIF would keep your server busy all day.
- **Screenshots, logos and drawings:** this test doesn't cover them. It was all photos.

Images are usually already compressed, so your server's text compression won't help them. For HTML, CSS and scripts, I ran a separate test of [Zstandard, Brotli and gzip on 2,000 homepages](/posts/zstd-vs-brotli-vs-gzip/).

## How I tested

- **Photos:** the 24 [Kodak test images](https://r0k.us/graphics/kodak/) and 41 professional photos from the [CLIC 2020](https://www.tensorflow.org/datasets/catalog/clic) compression challenge, 0.2 to 2.8 megapixels.
- **Encoders:** libjpeg-turbo 2.1.5 (progressive, optimised), libwebp 1.5.0 (`-m 4` and `-m 6`), libavif 1.2.1 with aom 3.12.1 (`-s 6` and `-s 2`), libjxl 0.11.2 (`-e 7` and `-e 9`).
- **Settings:** quality 30, 40, 50, 60, 70, 75, 80, 85, 90 and 95 for each. That's 65 × 7 × 10 = 4,550 files, with no failures.
- **Score:** [SSIMULACRA2](https://github.com/cloudinary/ssimulacra2), which estimates how people would rate the picture. Its authors describe 70 as high quality and 90 as visually lossless. JPEG 80 scored 77 on the median photo.
- **Matching:** for each photo I took the JPEG's score, found the point where the other format reached the same score, and compared sizes there, estimating between the two nearest settings.

**What to be careful with:**

- A score is not a person. SSIMULACRA2 was made by one of JPEG XL's authors, and an encoder can do well on a measure from the same people.
- JPEG and WebP stored colour at reduced detail (4:2:0), which is `cjpeg`'s default and the only option in lossy WebP. AVIF and JPEG XL kept full colour. AVIF at 4:2:0 could be smaller, and I didn't test it.
- I didn't test MozJPEG or Jpegli, which make smaller JPEGs than libjpeg-turbo. They would narrow every gap here.

Every result is in [image-format-benchmark](https://github.com/ScriptXeno/image-format-benchmark), with the scripts to run it on your own photos.

## FAQ

### Is AVIF better than WebP?

For photos, yes. At the same score as JPEG 80, AVIF files were 21% smaller than the JPEG and WebP files 6% smaller. WebP is faster to encode and works in slightly more browsers.

### Is JPEG XL better than AVIF?

At normal speed it made slightly smaller files in the same time. AVIF works in many more browsers, so it's still the safer single choice.

### What AVIF quality equals JPEG 80?

About 66 in `avifenc`. Most photos fell between 58 and 73.

### Should I convert my old JPEGs?

Start from the original if you have it. Converting a compressed JPEG again loses a little more detail, and part of the saving goes to storing the JPEG's own flaws.

### How do I convert a few images without installing anything?

A browser converter is enough. [ToolsPix's WebP converter](https://toolpixs.com/tools/webp-converter) turns JPEG and PNG files into WebP, or WebP back into JPEG or PNG. I ran a test JPEG through it and saw no upload request: the browser did the work. It uses one fixed quality setting and doesn't make AVIF, so for a whole site use the encoders above and choose the quality yourself. (ToolsPix and this blog link to each other. Nobody paid for this.)

### Does Chrome support JPEG XL?

Yes, from version 155. In versions 145 to 154 it was there but switched off.
