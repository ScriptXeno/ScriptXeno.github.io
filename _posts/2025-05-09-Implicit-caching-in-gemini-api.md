---
title: "Gemini Prompt Caching: Implicit vs Explicit, Cached Input Prices"
description: "Gemini prompt caching explained: implicit caching is on by default (95% off on Gemini 4), explicit caches cost storage per hour. Prices, minimums, code."
author: oceanofanything
date: 2025-05-09
tags: [gemini-api, implicit-caching, google-ai, token-savings, ai-cost-reduction]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-09-Implicit-caching-in-gemini-api-images@main/cover-v2.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2025-05-09-Implicit-caching-in-gemini-api-images@main/cover-v2-800w.webp
  alt: "Shelf price card for Gemini prompt caching: 95% off cached input, from $3.00 to $0.15 per million tokens"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
category: [AI, Google]
permalink: /google-gemini-api-implicit-caching/
twitter_embed: "true"
---

Gemini prompt caching comes in two kinds. **Implicit caching** is on by default for every Gemini 2.5 and newer model: when a request starts with the same tokens as a recent one, the repeated part is billed as cached input, 95% cheaper on the Gemini 4 models and up to 90% cheaper on Gemini 3 and 2.5. **Explicit caching** lets you create a cache yourself, with a set lifetime, and pay an hourly storage fee for it. It works on Gemini 3 and 2.5 models only; Gemini 4 is implicit-only.

For most apps the answer is simple: put your static context first, let implicit caching do its job, and check the cached token count in the response. Reach for explicit caching only on Gemini 3 when you reuse a big document often enough to beat the storage fee (the math is below).

I read Google's [caching docs](https://aistudio.google.com/docs/caching), the [generateContent caching page](https://aistudio.google.com/docs/caching?generate-content=true) and the [pricing page](https://aistudio.google.com/docs/pricing) on December 8, 2026. Prices are as of that date and Google changes them often.

## TL;DR

- Implicit caching: automatic, no storage fee, no setup. Minimum prompt of **4,096 tokens** on Gemini 4 and Gemini 3 models, **2,048 tokens** on Gemini 2.5.
- Cached input discount: **95%** on Gemini 4 (for example $0.15 instead of $3.00 per million tokens on gemini-4-neon), **90%** on Gemini 3.8 Flash and 3.6 Flash.
- Implicit hits are best effort. Google says caches live "up to 24 hours" in memory, with "no guaranteed retention window or cost savings".
- Explicit caching: beta, `v1beta` endpoints, Gemini 3 and 2.5 only, default TTL of 1 hour, billed for storage per million tokens per hour.
- To see whether you hit the cache, read `usage_metadata.cached_content_token_count` (generateContent) or `usage.total_cached_tokens` (Interactions API).

## Implicit vs explicit caching at a glance

| | Implicit caching | Explicit caching |
|---|---|---|
| Setup | None, on by default | You create a cache with `client.caches.create` |
| Models | Gemini 2.5 and newer, including Gemini 4 | Gemini 3 and Gemini 2.5 only (not Gemini 4) |
| Minimum prompt | 4,096 tokens (Gemini 4 and 3), 2,048 (Gemini 2.5) | "Varies by model" per the docs |
| Lifetime | Best effort, up to 24 hours in RAM | TTL you set; 1 hour if you don't |
| Storage fee | None | Per 1M tokens per hour (see prices) |
| Guaranteed discount | No | Yes, while the cache exists |
| API | generateContent and Interactions API | generateContent (`v1beta`) |

One rule catches people out: "Implicit caching doesn't apply when a request uses an explicit cache." Any extra tokens you send next to an explicit cache are billed at the normal input rate.

## Gemini cached input prices (December 2026)

Paid tier, standard processing, US dollars per million tokens, from the [pricing page](https://aistudio.google.com/docs/pricing):

| Model | Input | Cached input | Discount | Explicit cache storage (per 1M tokens per hour) |
|---|---|---|---|---|
| gemini-4-neon | $3.00 | $0.15 | 95% | Implicit only |
| gemini-4-carbon | $4.00 | $0.20 | 95% | Implicit only |
| gemini-4-hydrogen | $1.50 | $0.075 | 95% | Implicit only |
| gemini-3.8-flash | $0.75 | $0.075 | 90% | $0.50 |
| gemini-3.6-flash | $0.75 | $0.075 | 90% | $0.50 |
| gemini-3.1-pro-preview (prompts up to 200k) | $2.00 | $0.20 | 90% | $4.50 |
| gemini-3.1-pro-preview (prompts over 200k) | $4.00 | $0.40 | 90% | $4.50 |
| gemini-3.1-flash-lite (text, image, video) | $0.25 | $0.025 | 90% | $1.00 |

Two dated changes to plan for:

- Gemini 3.8 Flash and 3.6 Flash go up on **January 1, 2027**: input to $1.50, cached input to $0.15 and storage to $1.00 per million tokens per hour.
- gemini-4-argon is deprecated. From **December 15, 2026** requests to it route to Gemini 4 Carbon, which has the same $4.00 / $0.20 pricing.

Gemini 2.5 Pro and 2.5 Flash are no longer on the pricing page. When I checked it on November 30, 2026, it said both were deprecated and route to other models from December 1, 2026, so new projects should start on Gemini 3 or 4.

Batch and Flex processing halve the input price and the cached price on most models (for example $0.075 cached on gemini-4-neon in Batch), so a batch job that also hits the cache is the cheapest way to push a large shared context through Gemini.

## How implicit caching works

Gemini looks at the start of your request. If the first few thousand tokens match a request it processed recently, those tokens come from the cache and are billed at the cached rate. Everything after the first difference is billed normally. That means the order of your prompt decides your bill.

Google's docs give these rules for more hits:

1. **Static content first, changing content last.** On Gemini 4 the order that caches best is: config (including `thinking_level`), then tools, then the system instruction, then the conversation history and the new user input.
2. **Don't change `thinking_level` mid-session.** The docs say it "invalidates 100% of your cache".
3. **Keep tool lists stable.** Adding, removing or reordering tools invalidates the system instruction and the whole history after it.
4. **No timestamps, UUIDs or session IDs in the system instruction.** One changing character near the top kills every hit after it.
5. **Make JSON deterministic.** Sort keys and keep arrays of files in the same order on every call.
6. **Send similar requests close together.** Retention is best effort, so a burst of requests shares a cache better than the same requests spread over a day.

Gemini 4 has one more rule that matters for chat apps: each request recomputes the last 2,050 tokens at the standard rate. A short follow-up message in a long chat still pays full price for that trailing window, so very short turns save less than you'd expect.

## Check whether a request hit the cache

With the `google-genai` Python SDK and generateContent:

```python
from google import genai

client = genai.Client()

# The long, unchanging context goes first; the question goes last.
with open("handbook.txt") as f:
    handbook = f.read()

for question in ["What is the refund window?", "Who approves travel?"]:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[handbook, question],
    )
    usage = response.usage_metadata
    print(usage.prompt_token_count, usage.cached_content_token_count)
```

The first call should show no cached tokens. If the handbook is over 4,096 tokens, the second call should show most of the prompt as cached. In JavaScript and REST the fields are `usageMetadata.promptTokenCount` and `usageMetadata.cachedContentTokenCount`. In the newer Interactions API, read `usage.total_cached_tokens` and `usage.total_input_tokens`. Google suggests tracking cached tokens divided by input tokens as your hit rate.

## How explicit caching works

Explicit caching is still marked beta, so you call it through `v1beta`. You upload or pass the content once, get a cache name back, and reference that name in later requests. This example follows the docs' own:

```python
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model_name = "gemini-3.8-flash"

with open("handbook.txt") as f:
    handbook = f.read()

cache = client.caches.create(
    model=model_name,
    config=types.CreateCachedContentConfig(
        display_name="company-handbook",
        system_instruction="Answer questions using the company handbook.",
        contents=[handbook],
        ttl="3600s",
    ),
)

response = client.models.generate_content(
    model=model_name,
    contents="What is the refund window?",
    config=types.GenerateContentConfig(cached_content=cache.name),
)
print(response.usage_metadata)
```

What else the docs say about explicit caches:

- **TTL:** one hour by default. Set `ttl` as seconds ("300s") or set `expire_time`. There are "no minimum or maximum bounds".
- **Update or delete:** `client.caches.update(name=..., config=types.UpdateCachedContentConfig(ttl="300s"))` changes only the TTL or expiry. `client.caches.delete(cache.name)` removes it. `client.caches.list()` lists them.
- **No read-back:** you can see a cache's metadata (model, display name, token count, expiry) but not its content.
- **OpenAI library:** explicit caches also work through Gemini's OpenAI-compatible endpoint, passed in `extra_body`.

### When explicit caching pays off

Take 1 million cached tokens on Gemini 3.8 Flash at December 2026 prices. Storage costs $0.50 per hour. Each request that reads the cache instead of resending the tokens saves $0.75 minus $0.075, which is $0.675. So an explicit cache beats sending the tokens uncached once you use it about once an hour or more.

The real comparison, though, is with implicit caching, which gives the same 90% discount with no storage fee whenever it hits. Explicit caching earns its fee only when implicit hits are unreliable for you: requests spread far apart, many different users sharing one big document, or a budget where you need the discount guaranteed rather than likely. On Gemini 4 the question doesn't come up, because only implicit caching exists.

## Limits and gotchas

- **No guarantee on implicit hits.** Google calls implicit caching "opportunistic". Keep-alive or priming requests "do not guarantee" retention either.
- **You can't turn implicit caching off,** and you don't need to: there is no extra charge for it.
- **Small prompts never cache.** Under 4,096 tokens on Gemini 3 and 4 (2,048 on 2.5), every token is billed at the full rate.
- **Explicit caches cost money while idle.** Set a TTL that matches how long you really need the cache, or delete it when the job ends.
- **Mixing doesn't stack.** A request that uses an explicit cache gets no implicit discount on the rest of its tokens.

Caching is one of the cheapest ways to cut an LLM bill, but a long context still costs money every turn. Our [AI agent runaway cost controls checklist](/posts/ai-agent-runaway-cost-controls-checklist/) covers the other guards, such as spend caps and context limits.

## How Gemini compares with other providers

Automatic caching is now standard. OpenAI applies prompt caching by default on supported models ([OpenAI docs](https://developers.openai.com/api/docs/guides/prompt-caching)), and Moonshot bills [cached input on Kimi K3 at about 90% less](/posts/kimi-k3-kimi-code-cli-vs-claude-code/). What differs is the discount, the minimum prompt size and how long caches live, so compare them for your own prompt sizes rather than on headline percentages. Gemini 4's 95% cached discount is at the generous end.

## Launch history

Google [launched implicit caching in May 2025](https://developers.googleblog.com/en/gemini-2-5-models-now-support-implicit-caching/) for Gemini 2.5 Pro and 2.5 Flash, with a 75% discount on cache hits and minimums of 1,024 tokens (2.5 Flash) and 2,048 tokens (2.5 Pro). Explicit caching existed before that, and developers had complained about surprise bills from it, so automatic caching was partly an answer to that feedback. Logan Kilpatrick announced the launch on X:

{% raw %}
<div id="tweet-container" data-tweet-id="1920834573610393637"></div>
{% endraw %}

Since then the discount has grown (90% on Gemini 3, 95% on Gemini 4) and the minimum has risen to 4,096 tokens on newer models.

## FAQ

### What is Gemini prompt caching?

It is Gemini's way of billing repeated prompt tokens at a lower rate. Implicit caching does it automatically when a request shares its opening tokens with a recent one. Explicit caching lets you store content yourself and reference it by name.

### How much does cached input cost on Gemini?

As of December 8, 2026: $0.15 per million tokens on gemini-4-neon (input $3.00), $0.075 on gemini-4-hydrogen and gemini-3.8-flash, $0.20 on gemini-3.1-pro-preview for prompts up to 200k tokens. That is 95% off on Gemini 4 and 90% off on Gemini 3.

### Is implicit caching enabled by default?

Yes. Google's docs say it "is enabled by default on all Gemini 2.5 and newer models", with no setting needed and no storage fee.

### Does Gemini 4 support explicit caching?

No. The docs say "Explicit caching is not supported for Gemini 4 models". Gemini 4 uses implicit caching only.

### What is the minimum token count for Gemini caching?

4,096 input tokens on Gemini 4 and Gemini 3 models and 2,048 on Gemini 2.5 for implicit caching. For explicit caching the docs only say the minimum "varies by model".

### How long does a Gemini cache last?

Implicit caches are best effort, up to 24 hours in memory, with no guarantee. Explicit caches last for the TTL you set, one hour by default.

### How do I know if my Gemini request used the cache?

Read `cached_content_token_count` in the response's `usage_metadata` (Python, generateContent), `cachedContentTokenCount` in JavaScript and REST, or `usage.total_cached_tokens` in the Interactions API. Zero means no hit.
