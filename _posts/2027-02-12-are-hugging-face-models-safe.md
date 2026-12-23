---
title: "Are Hugging Face Models Safe to Download?"
seo_title: "Are Hugging Face Models Safe? 3.3 Million Checked"
description: "It depends on the file type. Of 2.6 million Hugging Face models with weights, 23% include a pickle file, which can run code when it loads. How to check yours."
author: oceanofanything
date: 2027-02-12 09:00:00 +0530
categories: [AI Tools, Developer Platforms]
tags: [local llm, AI safety, cybersecurity, original research]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-12-are-hugging-face-models-safe-images@main/2027-02-12-are-hugging-face-models-safe.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-12-are-hugging-face-models-safe-images@main/thumb-800w.webp
  alt: "Four dark forks standing in a row on a lilac background. The third one holds a green gherkin"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
Most of them are, and you can usually tell from the file name. Models saved as `.safetensors` or `.gguf` hold numbers and settings. Models saved the older way, as `.bin`, `.pt`, `.pth`, `.ckpt` or `.pkl`, are normally Python pickle files, and [a pickle can run code on your computer](https://huggingface.co/docs/hub/security-pickle) at the moment it's loaded.

To see how common the older kind still is, I collected the file list of every public model on Hugging Face on 18 December 2026. That's 3,341,140 models.

> **In short:** 23% of models with weights include a pickle file, and 14% come only as pickle. It's mostly an old habit: 70% of models uploaded in 2022 are pickle only, against 9% in 2026. Pick the safetensors or GGUF version when there is one. If there's only a pickle, load it with PyTorch 2.6 or newer and leave `weights_only` switched on.
{: .prompt-tip }

## Which file types can run code

| File | What it is | Can loading it run code? |
|---|---|---|
| `.safetensors` | Weights only | No, it was [made for that reason](https://huggingface.co/docs/safetensors/index) |
| `.gguf` | Weights and settings for llama.cpp, Ollama and LM Studio | Not by design |
| `.bin`, `.pt`, `.pth`, `.ckpt` | Usually a PyTorch pickle | Yes |
| `.pkl`, `.joblib` | Python pickle, common for scikit-learn models | Yes |
| `.py` | Code that comes with the model | Yes, if you allow it with `trust_remote_code=True` |

"Not by design" isn't a promise. Any program that reads a file can have a bug in the reader. The difference is that a pickle doesn't need a bug, because running instructions is how the format works.

This has been used for real. In February 2024 the security company JFrog [found about 100 models](https://jfrog.com/blog/data-scientists-targeted-by-malicious-hugging-face-ml-models-with-silent-backdoor/) on Hugging Face with harmful code in them. One opened a connection that gave a stranger control of the computer.

## Pickle is fading, but the old models are still there

![Bar chart of Hugging Face models by upload year. Pickle only: 70% in 2022, 53% in 2023, 9% in 2024, 7% in 2025 and 9% in 2026. No pickle: 9% in 2022, rising to 85% in 2026](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-02-12-are-hugging-face-models-safe-images@main/chart.webp){: width="1200" height="598" }

| Uploaded in | Models with weights | Only pickle | Any pickle |
|---|---|---|---|
| 2022 | 73,120 | 70% | 91% |
| 2023 | 244,151 | 53% | 68% |
| 2024 | 613,074 | 9% | 15% |
| 2025 | 800,350 | 7% | 18% |
| 2026 | 896,475 | 9% | 15% |
| All | 2,627,170 | 14% | 23% |

The big change came between 2023 and 2024. It hasn't moved much since then, so about one new model in eleven still arrives only as a pickle.

The 2022 row includes everything older, because Hugging Face gives those models a 2022 date.

## Popular models are safer than the average

Among the 60,768 models with 1,000 or more downloads in the last 30 days, 10% include a pickle and 3% have nothing else.

A research team measured the same group [in March 2025](https://arxiv.org/abs/2508.15987) and found pickle in 44.9% of it. That's a big drop, but part of it comes from the group itself changing. It has grown from 16,661 models to 60,768, and 62% of it is now GGUF files, which people run at home. Leave the GGUF ones out and 27% include a pickle. My count is also a little stricter than theirs may be. With every `.bin` and training file included, I get 12% instead of 10%.

Some of the most-used models still come only as pickles:

| Model | What it does | Downloads in 30 days |
|---|---|---|
| hexgrad/Kokoro-82M | Text to speech | 13.8M |
| facebook/contriever | Search embeddings | 8.2M |
| Bingsu/adetailer | Finds faces and hands for image tools | 7.1M |
| coqui/XTTS-v2 | Voice cloning | 4.4M |
| pyannote/segmentation-3.0 | Tells speakers apart | 4.1M |

I'm not saying these are dangerous. They're well-known projects, and most were made before safetensors was the normal choice. But speech and image tools often download models like these for you, so you may have pickles on your computer without having picked one.

## The 99,048 models nobody asked for

One thing nearly spoiled the numbers. Pickle uploads jumped in autumn 2025, and it turned out to be one project. [BlockAssist](https://github.com/gensyn-ai/blockassist) trains an assistant while you play Minecraft and uploads the result to your Hugging Face account. Its users made 99,048 of these, with names like `blockassist-bc-peaceful_wary_owl`.

Together they had 15 downloads in the last month. I left them out of every percentage on this page. With them, 26% of models would include a pickle instead of 23%.

## What Hugging Face's own scanners say

Hugging Face runs uploaded files through [several scanners](https://huggingface.co/docs/hub/security-malware) and shows the result next to each file. On 23 December I collected those results for the pickle-only models: all 624 with 10,000 or more downloads a month, and 600 picked at random from the rest.

| | Popular (10,000+ downloads) | Random |
|---|---|---|
| Models that still had pickle files | 619 | 592 |
| No scan result shown | 79 | 72 |
| Marked unsafe | 8 | 16 |
| Marked caution or suspicious | 29 | 80 |

So 1.5% of the scanned popular models and 3.1% of the random ones carry an "unsafe" mark. That sounds worse than it probably is:

- **In the random group,** nine of the 16 have names from Hugging Face's own beginner course on reinforcement learning, such as CartPole and Pixelcopter. The course [tells students](https://huggingface.co/learn/deep-rl-course/unit4/hands-on) to save the whole model with `torch.save(model, ...)`. That makes the file point to the student's own code, and the virus scan reports it as possible malware.
- **In the popular group,** four of the eight are YOLO image models and three are language models from the Flair library. The author of `Bingsu/adetailer` [explains the mark](https://huggingface.co/Bingsu/adetailer) on the model page: the files use `getattr`, a normal Python function that attackers also like.

In 23 of the 24 models marked unsafe, at least one other scanner called the same files safe. I can't prove that any of them is harmless, and neither can a scanner. A mark tells you that the file does more than load numbers. A missing mark doesn't tell you much either, because about one model in eight had no result at all. The virus scan also [skips files of 2 GB and over](https://huggingface.co/docs/hub/security-malware), and many models are bigger than that.

## How to stay safe

**1. Look at the file list first.** Open the model's page and click "Files and versions". If there's a `.safetensors` or `.gguf` file, use that one.

**2. Tell your code to refuse pickles.** In Transformers:

```python
from transformers import AutoModel

model = AutoModel.from_pretrained("name/of-model", use_safetensors=True)
```

It stops with an error if there's no safetensors file, so you find out before anything is loaded.

**3. Update PyTorch.** Since version 2.6, `torch.load` [only accepts plain weights by default](https://github.com/pytorch/pytorch/releases/tag/v2.6.0). In older versions even that safe mode [could be broken](https://github.com/advisories/GHSA-53q9-r3pm-6pq6), which is why Transformers refuses to open pickles with anything older than 2.6.

```bash
python -c "import torch; print(torch.__version__)"
```

**4. Don't switch the protection off.** Some install guides tell you to add `weights_only=False` or `trust_remote_code=True` to get past an error. Both let the model run its own code. Only do it for a project you would also install software from.

**5. If you need a pickle-only model, convert it once.** Hugging Face has a [converter](https://huggingface.co/docs/safetensors/convert-weights) that does the risky part on its own servers and offers the safetensors version back to the project. You can also load the pickle in a container with no network and no access to your files.

If you run models through [Ollama](/posts/most-popular-ollama-models/) you're mostly using GGUF already, and the same goes for [local coding models](/posts/local-llm-for-coding-tested/).

A safe file type doesn't tell you whether the model itself is any good, or what it was trained to do. It only means that opening the file won't run someone else's program.

## How I counted

- **What I read:** the file names, dates, tags and download counts of all 3,341,140 public models, from Hugging Face's public API on 18 December 2026. I didn't download any models.
- **Models with weights:** 2,627,170. The rest are empty, hold only a description, or are BlockAssist uploads.
- **What counts as pickle:** `.pt`, `.pth`, `.ckpt`, `.pkl` and `.joblib` files, plus `.bin` files with the standard PyTorch weight names. Leftover training files such as `training_args.bin` are pickles too, but I didn't count them, because you don't need them to run the model.
- **It goes by file name.** A `.pt` file isn't always a pickle inside, and an oddly named pickle would be missed.
- **Scanner results:** a model counts as unsafe if Hugging Face's overall mark on any of its pickle files is unsafe. Some of its scans were still waiting in a queue.
- **Check:** I fetched 60 random models again on 23 December. 59 gave the same result, and one had been taken down.

The yearly totals and the scripts are in [ScriptXeno/huggingface-model-census](https://github.com/ScriptXeno/huggingface-model-census).

## FAQ

### Can a Hugging Face model contain a virus?

It can contain code that runs when the model is loaded, if it's a pickle file or comes with its own Python code. Hugging Face scans uploads and shows a warning, but it doesn't stop you from downloading a flagged file.

### Is safetensors safer than pickle?

Yes. A safetensors file holds only the model's numbers and a short description of them, so loading it doesn't run anything.

### Are GGUF files safe?

The format has no way to include a program, so it's much safer than pickle. Keep llama.cpp, Ollama or LM Studio updated, since a bug in the app that reads the file is the remaining risk.

### Is a .bin file always dangerous?

No. Most are ordinary weights. The problem is that you can't tell from the name, so use the safetensors version if there is one.
