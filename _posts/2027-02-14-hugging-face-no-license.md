---
title: "No License on Hugging Face: Can You Use the Model?"
description: "57% of Hugging Face models have no license tag. What that means for you, where the real terms are often hidden, and how to check a model in two minutes."
author: oceanofanything
date: 2027-02-14 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [local llm, open-source, original research]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-14-hugging-face-no-license-images@main/2027-02-14-hugging-face-no-license.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-14-hugging-face-no-license-images@main/thumb-800w.webp
  alt: "Seven tin cans on a shelf against a yellow wall. Three have labels reading MIT, Apache and CC BY. Four have no label"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
For anything beyond trying it out, treat it as a no until you find the terms. When someone publishes work without a license, [copyright still applies](https://choosealicense.com/no-permission/) and nobody else has automatic permission to copy, change or share it.

But a missing tag on Hugging Face often means the author forgot to fill in a field. The terms may be in the text, in a file, or on the project's GitHub page, and they aren't always the ones you'd hope for.

> **In short:** on 18 December 2026, 57% of the 2.6 million Hugging Face models with weights had no license tag. Among models with 100,000 or more downloads a month it was 8%. Before you use one in a product, check the page text, the file list, the base model and the GitHub project, in that order.
{: .prompt-tip }

This is general information, not legal advice. If money depends on the answer, ask a lawyer.

## How many models have no license

I read the public details of every model on Hugging Face and kept the 2,627,170 that contain weights. Of those, 1,501,298 have no license tag.

![Bar chart of models with no license by downloads in the last 30 days: 67% of models with 0 to 9 downloads, 41% with 10 to 99, 33% with 100 to 999, 20% with 1,000 to 9,999, 12% with 10,000 to 99,999 and 8% with 100,000 or more](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-14-hugging-face-no-license-images@main/chart.webp){: width="1200" height="578" }

Most of the gap is at the quiet end. A third of the untagged models had no downloads at all in the last month.

Does the page text say it instead? Rarely. I opened 250 untagged models at random, and of the 249 that loaded, four named an actual license in the text. 106 had no README, and 62 still had the blank line from the template: "License: [More Information Needed]".

It's getting better. Of the models uploaded in 2026, just under half have no tag, compared with 62% in 2025.

## Six popular models with no license tag

These are the ones worth knowing about, because people build on them. I looked for the terms of each one by hand on 23 December.

| Model | Downloads in 30 days | Where the terms are | What they say |
|---|---|---|---|
| openai/clip-vit-base-patch32 | 15.4M | Only on [GitHub](https://github.com/openai/CLIP/blob/main/LICENSE) | MIT |
| facebook/contriever | 8.2M | Only on [GitHub](https://github.com/facebookresearch/contriever/blob/main/LICENSE) | Non-commercial (CC BY-NC 4.0) |
| k2-fsa/OmniVoice | 3.4M | Bottom of the [model page](https://huggingface.co/k2-fsa/OmniVoice) | Code is Apache 2.0, the model is non-commercial |
| microsoft/wavlm-large | 3.3M | Link on the page to [GitHub](https://github.com/microsoft/UniSpeech/blob/main/LICENSE) | CC BY-SA 3.0, so changed versions keep the same license |
| Qwen/Qwen2.5-VL-3B-Instruct | 1.9M | [LICENSE file](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE) | Research license, non-commercial only |
| deepseek-ai/DeepSeek-V3 | 1.1M | [Model page](https://huggingface.co/deepseek-ai/DeepSeek-V3) and two license files | Commercial use allowed, under its own model license |

Three of the six don't allow commercial use, and you wouldn't know it from the tags. The Qwen one catches people out most easily, because many other Qwen models are Apache 2.0.

A license on GitHub is usually written for the code. When it's the only one you can find, it's a strong hint about the model, but it isn't a clear yes.

## Doesn't Hugging Face give you permission?

A little. Its [terms of service](https://huggingface.co/terms-of-service) say that anyone who makes a repository public gives other users a license to use, copy and change the content "through our Services and functionalities".

That covers viewing and downloading the model on Hugging Face. Whether it stretches to running the model inside your own product is much less clear, and I wouldn't bet a business on it. The same terms say that if the content carries its own license, that license is meant to apply.

## How to check a model in two minutes

**1. Look for the tag.** It's near the top of the model page, as "License: apache-2.0" or similar. If it says "other", click through and read it.

**2. Search the page.** Press Ctrl+F and type `license`, then `commercial`.

**3. Open "Files and versions".** Look for `LICENSE`, `LICENSE-MODEL`, `NOTICE` or `USE_POLICY`.

**4. Check the base model.** If the model is a fine-tune or a smaller GGUF copy of another one, the original's terms normally still apply. 342,015 of the untagged models name the model they came from, so this is often the quickest answer.

**5. Follow the links to GitHub or the paper.** Research models often keep their license there.

**6. Ask.** Open the "Community" tab and ask the author to add a license. It takes them one line, and you'll have the answer in writing.

If you've done all that and found nothing, choose another model. You can [filter the model list by license](https://huggingface.co/models?license=license:apache-2.0) to see only the ones with clear terms.

To check a list of models at once, this needs nothing but Python:

```python
import json, urllib.request

def license_of(model):
    url = f"https://huggingface.co/api/models/{model}"
    tags = json.load(urllib.request.urlopen(url))["tags"]
    return [t for t in tags if t.startswith("license:")] or "none stated"

for model in ["facebook/contriever", "Qwen/Qwen3-8B"]:
    print(model, license_of(model))
```

```text
facebook/contriever none stated
Qwen/Qwen3-8B ['license:apache-2.0']
```

## What the common tags mean

| Tag | Share of models | In plain words |
|---|---|---|
| `apache-2.0` | 21.9% | Use it for anything, including paid products. Keep the license and notices |
| `mit` | 7.3% | The same, with a shorter license to include |
| `other` | 5.1% | The author's own terms. Read them |
| `llama2` to `llama3.3` | 1.5% | Meta's own license. Commercial use is allowed, with conditions |
| `creativeml-openrail-m` | 1.2% | Commercial use is allowed, with a list of banned uses |
| `cc-by-nc-4.0` | 1.0% | Not for commercial use |
| `gemma` | 0.6% | Google's own terms, with a list of banned uses |
| No tag | 57.1% | Find out first |

## A tag isn't proof either

The tag is something the uploader typed in, so it can be wrong or incomplete. An [audit published in February 2026](https://arxiv.org/abs/2602.08816) looked at 6,664 models and found that 95.8% didn't include the full license text, which licenses such as MIT and Apache 2.0 ask for.

[Another study](https://arxiv.org/abs/2509.09873) followed models into 140,000 GitHub projects. In 35.5% of the cases where a model went into an app, limits in the model's license were gone by the time the app was published.

So for a product, read the original model's license yourself, save a copy of it with the date, and keep it with your code.

## If you publish models, add one line

Put this at the top of your `README.md`:

```yaml
---
license: apache-2.0
---
```

Use the license you want, from Hugging Face's [list of names](https://huggingface.co/docs/hub/repositories-licenses). If your model is based on another one, its license has to allow your choice. 661,323 of the untagged models don't have a README at all, so for those this would be the whole job.

The license tells you what you're allowed to do with a model. Whether the file is safe to open is a separate question, and I counted that too in [Are Hugging Face models safe to download?](/posts/are-hugging-face-models-safe/)

## How I counted

- **What I read:** the tags, file names, dates and downloads of all 3,341,140 public models, from Hugging Face's public API on 18 December 2026.
- **What I left out:** models with no weights, and 99,048 automatic uploads from one Minecraft project called BlockAssist.
- **What "no license" means here:** there's no license tag. The model may still have terms in its text or files, as the six above do. Only 10,888 of the untagged models have a license file.
- **Page text:** I checked it only for the 250 random models and the six above.
- **Downloads** are Hugging Face's own 30-day count.

The totals are in [ScriptXeno/huggingface-model-census](https://github.com/ScriptXeno/huggingface-model-census).

## FAQ

### Can I use a Hugging Face model with no license commercially?

Not safely. Without a license you don't have clear permission. Look for terms in the page text, the files, the base model and the GitHub project, and ask the author if there's nothing there.

### Are all Hugging Face models open source?

No. Each author chooses the terms. About 29% of models are tagged Apache 2.0 or MIT, which are true open source licenses.

### Does a fine-tuned model keep the original license?

Usually the original's terms still apply to the parts that came from it. A new tag on the fine-tune can't remove conditions set by the original author.

### What does "license: other" mean?

The author uses their own terms or one that isn't on Hugging Face's list. The page normally links to it, and you need to read it before using the model.
