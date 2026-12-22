---
title: "Most Popular Ollama Models: All-Time Pulls vs What People Pull Now"
seo_title: "Most Popular Ollama Models, Measured Over a Year"
description: "Llama 3.1 has the most Ollama pulls ever, but it ranks far lower for new ones. A year of library readings shows Qwen going from 17% to 48% of new pulls."
author: oceanofanything
date: 2027-02-08 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [local llm, original research, open-source]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-08-most-popular-ollama-models-images@main/2027-02-08-most-popular-ollama-models.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-08-most-popular-ollama-models-images@main/thumb-800w.webp
  alt: "Four pub hand pumps labelled Qwen 48%, Gemma 9%, Meta 8% and DeepSeek 3%. The glass beside Qwen is full and the other three are nearly empty"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
Sort the Ollama library by popularity and Llama 3.1 comes first, with 122 million pulls. It came out in 2024. The number next to it has been adding up ever since, so it tells you what people have pulled over the years, not what they pull today.

To see what is popular now, you need the same page at two dates. The Internet Archive keeps copies of it, so I took one from each month since December 2025, added my own reading from 23 December 2026, and subtracted.

> **In short:** Qwen models took 48% of new pulls in the first three weeks of December 2026, up from 17% a year earlier. Meta's models went from 19% to 8%. The three models adding the most pulls are Qwen 2.5, Qwen 3 and Qwen 3.5. Llama 3.1 is still first all-time and isn't in the top 15 for new pulls. A pull is a download, not a person, and some of these numbers are clearly machines.
{: .prompt-tip }

## The all-time list and the current list

These are the ten most-pulled models in the library on 23 December 2026, next to the ten that added the most pulls between 1 and 23 December.

| Rank | All-time | Pulls | Added most in December | New pulls |
|---|---|---|---|---|
| 1 | llama3.1 | 122.0M | qwen2.5 | 4.4M |
| 2 | nomic-embed-text | 101.5M | qwen3 | 3.5M |
| 3 | deepseek-r1 | 96.2M | qwen3.5 | 3.0M |
| 4 | llama3.2 | 90.2M | qwen4 | 2.0M |
| 5 | qwen2.5 | 52.4M | nomic-embed-text | 1.7M |
| 6 | qwen3 | 48.8M | gemma4 | 1.7M |
| 7 | gemma3 | 42.8M | qwen3.8 | 1.5M |
| 8 | gemma2 | 38.4M | llama3.2 | 1.4M |
| 9 | mistral | 34.5M | qwen2.5-coder | 1.0M |
| 10 | gemma4 | 31.9M | bge-m3 | 0.9M |

Llama 3.1 added 0.5 million in those 22 days, about 23,000 a day. Last December it was adding 47,000 a day. DeepSeek R1 fell further, from 79,000 a day to 27,000.

Qwen 4 is the newest name here. It wasn't in the library on 1 December and had 2 million pulls by the 23rd, even though its default download is 37 GB.

The library itself holds 286 models and 1.21 billion pulls. The top ten account for 54% of them.

## Qwen's share over a year

![Line chart of the share of new Ollama pulls by maker, from January to December 2026. Qwen starts at 17%, stays near 20% until June, passes 30% in September and ends at 48%. Meta starts at 19% and falls to 8%](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-08-most-popular-ollama-models-images@main/chart.webp){: width="1200" height="640" }

| Between these readings | New pulls | Qwen | Meta | Gemma | DeepSeek |
|---|---|---|---|---|---|
| 1 Dec 2025 and 8 Jan 2026 | 48.0M | 17% | 19% | 13% | 9% |
| 3 Mar and 1 Apr | 89.6M | 19% | 17% | 8% | 5% |
| 1 Jun and 2 Jul | 47.0M | 26% | 13% | 18% | 6% |
| 8 Aug and 2 Sep | 39.1M | 34% | 12% | 19% | 4% |
| 4 Oct and 5 Nov | 55.7M | 30% | 10% | 12% | 4% |
| 5 Nov and 1 Dec | 47.2M | 36% | 8% | 11% | 3% |
| 1 and 23 Dec 2026 | 38.7M | 48% | 8% | 9% | 3% |

The rest goes to embedding models and everyone else.

Qwen passed Meta in February and hasn't been behind since. Part of the last jump comes from other models slowing down, which I get to below. Qwen's own pulls did grow, from about 640,000 a day in November to 850,000 a day in December.

Over the whole year the leader is a model most people never chat with. `nomic-embed-text` added 55 million pulls. It turns text into vectors for search, so it gets downloaded by document chat apps and scripts that need an embedding model.

## Pulls are not people

Ollama's number counts downloads. A server that rebuilds every night and pulls the same model each time adds 365 a year. Three models in this data show how far that can go:

- **gemma2** was pulled between 67,000 and 90,000 times a day in every period from December 2025 to the end of November 2026. It's a 2024 model with two newer versions in the same library. Then in December it dropped to 9,000 a day.
- **llama3** went from 32,000 a day in December 2025 to 148,000 a day in March, and is at 5,000 a day now.
- **glm-ocr** reached 152,000 a day in June, after 31,000 in May, then went back to 27,000 in July.

People don't all stop using a model in the same week. A few large automated setups switching something on or off would look exactly like this. I can't see who is pulling, so that's my reading of it, not something Ollama has confirmed.

It cuts both ways. If machines held Gemma 2 up all year, machines could be behind some of Qwen 2.5's 200,000 a day too. Trust the direction over twelve months more than any single month.

## Which one should you pull?

Popularity won't tell you whether a model fits your machine. The download size gets you close, because the whole file has to fit in memory with some room left for the context. These are the default downloads, the ones you get when you don't add a tag:

| Model | Default download | Largest context listed | Reads images | Use it for |
|---|---|---|---|---|
| llama3.2 | 2.0 GB | 128K | No | Small laptops, simple text |
| qwen2.5 | 4.7 GB | 32K | No | Existing setups built on it |
| qwen3 | 5.2 GB | 40K | No | General text with tool use |
| qwen3.5 | 6.6 GB | 256K | Yes | A first general model to try |
| gemma4 | 6.6 GB | 128K | Yes | The same job, from Google |
| qwen3.8 | 18 GB | 256K | Yes | One large graphics card |
| qwen4 | 37 GB | 1M | Yes | Workstations with lots of memory |
| nomic-embed-text | 274 MB | 2K | No | Search over your own documents |

Two things catch people out:

- **You don't get the listed context by default.** [Ollama sets it from your graphics memory](https://docs.ollama.com/context-length): 4K tokens below 24 GB, 32K up to 48 GB, 256K above that. Raising it uses more memory.
- **A smaller tag is often the better choice.** `qwen3.5:4b` is a 3.3 GB download and `qwen3.5:2b` is 2.7 GB. When I [tested local models for coding](/posts/local-llm-for-coding-tested/) on two ordinary laptops, `qwen3.5:4b` had the best pass rate of the local ones, and a 4 GB graphics card had room for about 2.3 GB of model.

```shell
ollama pull qwen3.5:4b
ollama run qwen3.5:4b
ollama ps
```

`ollama ps` shows how much of the model is on the graphics card. If part of it is on the processor, expect it to be slow, and try a smaller tag.

If you already have something working on Qwen 2.5 or Llama 3.1, a chart is no reason to move. Run your own prompts on the new model first. If you're starting today, there's little reason to begin with a model from 2024 because it's at the top of the page.

## How I counted

- **Source:** 13 Internet Archive copies of [ollama.com/library](https://ollama.com/library), from 1 December 2025 to 1 December 2026, plus the live page on 23 December 2026. I used one copy a month, so the gaps run from 22 to 38 days.
- **New pulls** are the later number minus the earlier one. A model that wasn't in the earlier copy counts from zero.
- **Rounding:** Ollama shows counts above a million to one decimal, so each model's gain can be off by up to 0.1 million. That matters for small gains. It mostly cancels out across a whole family.
- **Families:** Qwen includes its coding, vision and embedding models. Meta is Llama, Code Llama and Muse. Models that other people fine-tuned from Llama count as "other".
- **Not covered:** models under personal accounts, and anything imported from Hugging Face or a local file.
- **A check from outside:** [DevToolHub's snapshot](https://devtoolhub.com/ollama-model-library-by-the-numbers/) from 5 September has 239 models and about 1.04 billion pulls. My 2 September copy has 239 models and 1.03 billion.

Every reading and the script are in [ScriptXeno/ollama-library-pulls](https://github.com/ScriptXeno/ollama-library-pulls), so you can group the models differently and see if the result holds.

## FAQ

### What is the most popular Ollama model?

By all-time pulls, Llama 3.1, with 122 million on 23 December 2026. By new pulls in December 2026, Qwen 2.5, with 4.4 million in 22 days.

### What does "pulls" mean on Ollama?

The number of times a model has been downloaded. The same person or server can add many, so it isn't a count of users.

### Is Llama 3.1 still worth using?

If it already does your job, yes. It's still being downloaded about 23,000 times a day. For a new project, compare it with a newer model of similar size on your own prompts first.

### Which Ollama model should I start with?

If you have about 8 GB of memory free, try `qwen3.5` or `gemma4`, both around 6.6 GB. With less, try `qwen3.5:4b` or `llama3.2`.
