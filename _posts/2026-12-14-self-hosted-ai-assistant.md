---
title: "Self-Hosted AI Assistant: 10 ChatGPT Alternatives (Dec 2026)"
description: "The best self-hosted AI assistant for most people is Open WebUI on Ollama. 10 ChatGPT alternatives compared with GitHub data, starter kits and RAM needs."
author: oceanofanything
date: 2026-12-14 09:00:00 +0530
categories: [Self-Hosting, AI Tools]
tags: [self-hosted, local llm, Ollama, ChatGPT, open-source, docker, docker-compose, n8n, ai tools, cybersecurity, LLM Integration]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-14-self-hosted-ai-assistant-images@main/2026-12-14-self-hosted-ai-assistant.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2026-12-14-self-hosted-ai-assistant-images@main/thumb-800w.webp
  alt: "Table of Ollama 4-bit model download sizes, from qwen3:4b at 2.5 GB to gpt-oss:120b at 65 GB, with the RAM or GPU each needs"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
hub: claude-code
---
The best self-hosted AI assistant for most people in December 2026 is Open WebUI running on top of Ollama: one Docker command gives you a private, ChatGPT-style chat with local models, user accounts and your own documents. Pick LibreChat instead if you mainly want one interface for paid APIs (Claude, GPT, Gemini) across a team, AnythingLLM if chatting with your own documents is the whole point, and Jan or LM Studio if you just want a desktop app on your laptop with no server at all. If you also want automations, n8n's self-hosted AI starter kit bundles n8n, Ollama, Qdrant and Postgres in one Docker Compose file.

I pulled the GitHub data below with `gh api` on December 5, 2026, and took every install command from each project's README or official docs on the same day. I didn't install all ten for this post, so behavior claims are the docs talking. The hardware numbers come from the Ollama model library, OpenAI's gpt-oss announcement and my own [local LLM coding benchmark](/posts/local-llm-for-coding-tested/). More AI tooling guides live in the [Claude Code hub](/claude-code/).

## TL;DR

- **Best overall:** [Open WebUI](https://github.com/open-webui/open-webui) (160,268 stars). Polished, built around Ollama, runs offline. Its license now has a branding clause, so read it if you plan to rebrand it.
- **Best for many cloud models and teams:** [LibreChat](https://github.com/LibreChat-AI/LibreChat), MIT licensed, owned by ClickHouse since November 2025.
- **Best for chatting with your documents:** [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm), desktop app or Docker, vector database built in.
- **Best for company knowledge across apps:** [Onyx](https://github.com/onyx-dot-app/onyx) (formerly Danswer), with connectors to 50+ apps.
- **Best desktop apps with no server:** [Jan](https://github.com/janhq/jan) (open source) and [LM Studio](https://lmstudio.ai/) (free, closed source, now with a headless server mode).
- **Best all-in-one starter kit:** n8n's [self-hosted AI starter kit](https://github.com/n8n-io/self-hosted-ai-starter-kit). For a bigger bundle that includes Open WebUI, see [local-ai-packaged](https://github.com/coleam00/local-ai-packaged).
- **Renamed or stalled:** LobeChat is now LobeHub, Perplexica is now Vane, GPT4All has had no commit since May 27, 2025, and h2oGPT is archived.
- **Hardware:** a 4B model runs on an 8 GB laptop, a 20B model wants about 16 GB, and a 70B model needs 48 GB or more. In my coding test the best local model passed 8 of 12 tasks; Claude Haiku and Sonnet passed 12.

## Comparison table

Data pulled from the GitHub API on December 5, 2026. "Latest release" is the newest GitHub release; LibreChat marks all its GitHub releases as pre-releases.

| Tool | What it is | GitHub stars | Latest release | License | Main language |
|---|---|---|---|---|---|
| [Open WebUI](https://github.com/open-webui/open-webui) | Web chat UI for Ollama and OpenAI-compatible APIs | 160,268 | v0.13.5 (Nov 25, 2026) | Open WebUI License (BSD-3 plus branding clause) | Svelte / Python |
| [LobeHub](https://github.com/lobehub/lobehub) (was LobeChat) | Web chat and agent workspace | 86,446 | v2.3.7 (Dec 3, 2026) | LobeHub Community License (Apache 2.0 plus conditions) | TypeScript |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | Desktop app or server for chat with documents | 68,923 | v1.20.0 (Nov 17, 2026) | MIT | JavaScript |
| [Cherry Studio](https://github.com/CherryHQ/cherry-studio) | Desktop AI client | 54,144 | v2.2.6 (Nov 30, 2026) | AGPL-3.0 | TypeScript |
| [LibreChat](https://github.com/LibreChat-AI/LibreChat) | Multi-provider web chat for teams | 47,853 | v0.8.9 (Nov 17, 2026) | MIT | TypeScript |
| [Jan](https://github.com/janhq/jan) | Offline desktop chat app | 46,437 | v0.8.8 (Oct 28, 2026) | Apache 2.0 | Rust |
| [Vane](https://github.com/ItzCrazyKns/Vane) (was Perplexica) | Self-hosted answer engine with web search | 38,412 | v1.12.2 (Apr 10, 2026) | MIT | TypeScript |
| [Khoj](https://github.com/khoj-ai/khoj) | Personal "second brain" over your notes | 38,352 | 2.0.0-beta.28 (Mar 26, 2026) | AGPL-3.0 | Python |
| [Onyx](https://github.com/onyx-dot-app/onyx) (was Danswer) | Team search and chat over company apps | 33,673 | v5.2.0 (Dec 3, 2026) | MIT, except `ee` folders | Python |
| [LM Studio](https://lmstudio.ai/) | Desktop app plus headless server (llmster) | n/a (app is closed source; [lms CLI](https://github.com/lmstudio-ai/lms) has 5,461) | n/a | Proprietary, free for home and work | n/a |

The engines and kits underneath:

| Project | Role | Stars | Status on Dec 5, 2026 | License |
|---|---|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | Runs local models, serves an API on port 11434 | 189,177 | v0.40.21 released Dec 4, 2026 | MIT |
| [n8n self-hosted AI starter kit](https://github.com/n8n-io/self-hosted-ai-starter-kit) | Compose file: n8n, Ollama, Qdrant, Postgres | 15,422 | No releases; last push Dec 3, 2026 | Apache 2.0 |
| [local-ai-packaged](https://github.com/coleam00/local-ai-packaged) | Bigger bundle: adds Open WebUI, Supabase, Flowise, SearXNG and more | 3,797 | Last push May 25, 2026 | Apache 2.0 |

## What changed in 2026: renames, licenses and quiet projects

Comparisons from 2024 and early 2025 use several names that are now out of date.

- **LobeChat is now LobeHub.** `github.com/lobehub/lobe-chat` now redirects to `lobehub/lobehub`, and the README pitches it as "Super-Agents on Your Team" rather than a chat UI.
- **Perplexica is now Vane.** The old repo redirects to `ItzCrazyKns/Vane`, and the Docker image is `itzcrazykns1337/vane`.
- **LibreChat changed hands.** ClickHouse [announced it acquired LibreChat](https://www.businesswire.com/news/home/20251104505230/en/ClickHouse-Acquires-LibreChat-to-Democratize-AI-Driven-Analytics-Through-the-Open-Source-Agentic-Data-Stack) on November 4, 2025. The repo moved to the `LibreChat-AI` organization and is still MIT licensed.
- **Open WebUI is no longer plain BSD.** A commit on April 18, 2025 added a branding clause: you may not remove or alter the "Open WebUI" name and logo unless you have 50 or fewer end users in a rolling 30-day window, written permission, or an enterprise license. Code from before that commit keeps its original BSD-3 terms ([LICENSE_HISTORY](https://github.com/open-webui/open-webui/blob/main/LICENSE_HISTORY)).
- **GPT4All has gone quiet.** Its last release is v3.10.0 from February 25, 2025, and the last commit on the main branch is from May 27, 2025. **h2oGPT** is archived on GitHub.
- **Khoj is slowing down.** The last commit is from August 2, 2026, the newest release is still a beta from March, and the README now leads with Pipali, the team's new "AI coworker" project.

## The picks

### 1. Open WebUI: the default choice

Open WebUI is a self-hosted chat interface that talks to Ollama for local models and to any OpenAI-compatible API for cloud ones. The README calls it a platform "built to run entirely offline". You get chat history, knowledge bases you can fill with your own documents, user accounts managed by an admin, and a desktop app for macOS, Windows and Linux if you don't want a server.

It's the closest thing to ChatGPT on your own box, especially if Ollama is already installed.

Install with Docker, from the [README](https://github.com/open-webui/open-webui) (the [quick start](https://docs.openwebui.com/getting-started/quick-start/) adds a `WEBUI_SECRET_KEY`, which I'd set):

```bash
docker run -d -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -v open-webui:/app/backend/data \
  -e WEBUI_SECRET_KEY=change-me \
  --name open-webui --restart always \
  ghcr.io/open-webui/open-webui:main
```

Then open `http://localhost:3000`. There's also a `:ollama` image tag that bundles Ollama in the same container, and `:cuda` for Nvidia GPUs. Without Docker: `pip install open-webui` then `open-webui serve` (Python 3.12).

**The catch:** the branding clause above matters if you want to resell or white-label it for more than 50 users. And the first account created becomes the administrator, per the quick-start docs, so create it before anyone else can reach the page.

### 2. LibreChat: one interface for every paid model

LibreChat is a ChatGPT-style web app that puts Anthropic, OpenAI, Google, AWS Bedrock, Azure and any OpenAI-compatible endpoint (Ollama included) behind one login. The v0.8.9 notes list chat projects, passkeys, MCP tools, agents with subagents and an admin panel. Authentication covers OAuth2, LDAP and email.

It's for teams that pay for API access and want one place to use it, with per-user accounts and token spend tools, rather than everyone holding their own ChatGPT and Claude subscriptions.

Install, from the [official local setup guide](https://www.librechat.ai/docs/quick_start/local_setup):

```bash
git clone https://github.com/LibreChat-AI/LibreChat.git
cd LibreChat
cp .env.example .env
docker compose up -d
```

Then open `http://localhost:3080`, register, and add an API key for your provider.

**The catch:** it's an API front end first. Local models work through custom endpoints in `librechat.yaml`, but Open WebUI makes Ollama easier. The ClickHouse deal didn't change the license, but ClickHouse bought it to build what it calls an open-source "agentic data stack" for analytics, so watch where the roadmap goes.

### 3. AnythingLLM: chat with your documents

AnythingLLM bundles the chat UI, document ingestion, embeddings and a vector database (LanceDB by default) into one app. It has agents, MCP support, scheduled tasks, and a built-in local model engine based on llama.cpp. Multi-user accounts, white-labeling and the embeddable website chat widget are Docker-only.

It's for people whose main question is "how do I ask questions about my PDFs without uploading them anywhere". The desktop app is the fastest route; the Docker version is for sharing with a team.

Docker install, from [HOW_TO_USE_DOCKER.md](https://github.com/Mintplex-Labs/anything-llm/blob/master/docker/HOW_TO_USE_DOCKER.md):

```bash
export STORAGE_LOCATION=$HOME/anythingllm && \
mkdir -p $STORAGE_LOCATION && \
touch "$STORAGE_LOCATION/.env" && \
docker run -d --rm -p 3001:3001 \
--cap-add SYS_ADMIN \
-v ${STORAGE_LOCATION}:/app/server/storage \
-v ${STORAGE_LOCATION}/.env:/app/server/.env \
-e STORAGE_DIR="/app/server/storage" \
mintplexlabs/anythingllm
```

**The catch:** anonymous telemetry (via PostHog) is on by default. Set `DISABLE_TELEMETRY=true` in the `.env` or turn it off under Privacy in the sidebar. The container also asks for `SYS_ADMIN`, which is a broad Linux capability to hand out.

### 4. LobeHub (formerly LobeChat): agents with a nice UI

LobeHub is the best-looking interface on this list, and it now pitches itself as a home for agent teams rather than a chat UI. The Docker Compose setup starts PostgreSQL, Redis, RustFS file storage, SearXNG search and an agent gateway.

Install, from the [README](https://github.com/lobehub/lobehub):

```bash
mkdir lobehub && cd lobehub
bash <(curl -fsSL https://lobe.li/setup.sh) -l en
docker compose up -d
```

Then open `http://localhost:3210`. On Windows it needs WSL 2.

**The catch:** the stack is heavier than Open WebUI's single container. The license allows commercial use without modification, but you need a commercial license to distribute a derivative work, and contributors agree the company can change the license.

### 5. Onyx (formerly Danswer): company knowledge

Onyx indexes 50+ workplace apps with their permissions, then answers questions over them with chat, deep research, custom agents and web search. It also exposes an MCP server so Claude Code or OpenCode can query the same knowledge.

It's for teams that want "ChatGPT that knows our wiki, our drive and our chat", not a personal assistant.

Install, from the README: `curl -fsSL https://onyx.app/install_onyx.sh | bash`. As with any piped install script, read it first.

**The catch:** the standard deployment is heavy. The [resourcing docs](https://docs.onyx.app/deployment/getting_started/resourcing) list a minimum of 4 vCPU and 10 GB RAM (16 GB preferred). Onyx Lite needs only 2 GB but cannot index documents. Code in the `ee` folders is under a separate enterprise license.

### 6. Jan: offline desktop app

Jan's README calls it an "open source alternative to ChatGPT that runs 100% offline on your computer". You download models from Hugging Face inside the app, can also connect cloud providers, and get an OpenAI-compatible API on `localhost:1337` for other tools. It supports MCP.

It's for one person on one laptop. Installers exist for Windows, macOS and Linux, plus the Microsoft Store and Flathub.

**The catch:** it's not a server for your household or team. Each person installs it on their own machine.

### 7. LM Studio: desktop app, now with a headless server

LM Studio is the polished desktop app for downloading and running models with llama.cpp and MLX. Since its [July 8, 2025 announcement](https://lmstudio.ai/blog/free-for-work) it's "free to use both at home and at work", with no form to fill in. Its local server offers OpenAI-compatible endpoints on port 1234.

The newer part is llmster, a headless version for servers and GPU boxes with no display. From the [headless docs](https://lmstudio.ai/docs/developer/core/headless):

```bash
curl -fsSL https://lmstudio.ai/install.sh | bash
lms daemon up
lms server start
```

Pair it with Open WebUI or LibreChat as the chat front end.

**The catch:** the app is closed source. If "open source" is the reason you're self-hosting, use Ollama or Jan.

### 8. Khoj: a second brain over your notes

Khoj chats with local or cloud models over your files (PDF, Markdown, org-mode, Word, Notion) and the web, and has clients for the browser, Obsidian, Emacs, desktop, phone and WhatsApp. Self-hosting is covered in the [setup docs](https://docs.khoj.dev/get-started/setup).

**The catch:** activity has dropped (see above) and it's AGPL-3.0. Obsidian and Emacs users will like it most, but I'd wait to see where the team's focus lands.

### 9. Vane (formerly Perplexica): self-hosted Perplexity

Vane is an answer engine: it searches the web through a bundled SearXNG instance and writes cited answers using your chosen model. The [README](https://github.com/ItzCrazyKns/Vane) gives a one-container install:

```bash
docker run -d -p 3000:3000 -v vane-data:/home/vane/data --name vane itzcrazykns1337/vane:latest
```

**The catch:** it does one job (search answers), and the last release was in April 2026. Recent commits are small.

### 10. Cherry Studio: desktop client for many providers

Cherry Studio is a desktop workspace for models, agents and tools, with mobile apps for iOS and Android and a release on November 30, 2026. Like Jan, it runs on your machine, not on a server. It's AGPL-3.0, with a commercial license sold as an exemption.

## The starter kit angle: Ollama, UI, RAG and n8n in one compose file

A chat UI can't act on its own: read your inbox, summarize PDFs dropped in a folder, answer in Slack. Starter kits add the automation layer.

**n8n's self-hosted AI starter kit** combines n8n, Ollama, Qdrant as the vector store, and PostgreSQL. From the [README](https://github.com/n8n-io/self-hosted-ai-starter-kit):

```bash
git clone https://github.com/n8n-io/self-hosted-ai-starter-kit.git
cd self-hosted-ai-starter-kit
cp .env.example .env # update secrets and passwords inside
docker compose --profile cpu up
```

Use `--profile gpu-nvidia` or `--profile gpu-amd` (Linux) for a GPU. On Apple Silicon, Docker can't reach the GPU, so the README suggests running Ollama natively and pointing the kit at `host.docker.internal:11434`. Then open `http://localhost:5678`; the included workflow chats through Llama 3.2, which downloads on first run. The README itself says the kit is "not fully optimized for production environments", so treat it as a proof of concept. If you take it further, my [n8n self-hosting guide](/posts/how-to-self-host-n8n-installation-guide/) covers HTTPS, VPS sizing and the encryption-key pitfall.

The kit has no ChatGPT-style UI beyond n8n's chat panel. **local-ai-packaged** fills that gap by adding Open WebUI, Supabase, Flowise, Neo4j, SearXNG, Caddy for HTTPS and Langfuse, started with `python start_services.py --profile gpu-nvidia` (or `cpu`). It's a community project, and its last push was in May 2026. More n8n and Docker setups are in the [self-hosted automation hub](/self-hosted-automation/).

## Hardware reality: how much RAM and VRAM you need

The chat UI is cheap: Open WebUI's docs measured the slim image idling at about 300 MiB. The model is what costs memory. Here are download sizes for 4-bit (Q4) models from the Ollama library, checked December 5, 2026:

| Model (Ollama tag) | Download size | Where it fits (my reading) |
|---|---|---|
| [qwen3:4b](https://ollama.com/library/qwen3/tags) | 2.5 GB | Any 8 GB laptop, CPU is fine |
| qwen3:8b | 5.2 GB | 8 GB GPU, or 16 GB of system RAM |
| qwen3:14b | 9.3 GB | 12 GB GPU, or 16 GB RAM with patience |
| [gpt-oss:20b](https://ollama.com/library/gpt-oss/tags) | 14 GB | 16 GB of memory, per [OpenAI](https://openai.com/index/introducing-gpt-oss/) |
| qwen3:32b | 20 GB | 24 GB GPU |
| [llama3.3:70b](https://ollama.com/library/llama3.3/tags) | 43 GB | 48 GB of VRAM or 64 GB unified memory |
| gpt-oss:120b | 65 GB | One 80 GB GPU, per OpenAI |

The file size is a floor, not the total. Ollama's [context length docs](https://docs.ollama.com/context-length) say a larger context "will increase the amount of memory required", and Ollama picks the default context from your VRAM: 4k tokens under 24 GiB, 32k from 24 to 48 GiB, and 256k at 48 GiB and above. The same page recommends at least 64,000 tokens for agents, web search and coding tools, so plan a few GB of headroom on top of the download size if you'll upload documents.

A model that doesn't fit in VRAM spills into system RAM and slows down. In [my benchmark](/posts/local-llm-for-coding-tested/), qwen3.5:4b (3.3 GB) passed the same 8 of 12 coding tasks on an 8 GB ThinkPad and on a laptop with a 4 GB RTX 3050, but took a median 50 seconds per task on the ThinkPad against 19 on the GPU. The hardware changed the speed, not the answers, and Claude Haiku and Sonnet passed all 12. For quick private questions a small local model is fine. For hard work, I'd point a self-hosted UI at a cloud API before buying a bigger GPU.

Server-side apps add their own needs: Onyx standard wants 10 to 16 GB of RAM before any model, and LobeHub runs Postgres, Redis and SearXNG next to the app.

## How I'd choose

- **One laptop, no server, maximum privacy:** Jan, or LM Studio if you don't care about open source. Start with a 4B to 8B model.
- **A home server or VPS for you and family:** Open WebUI plus Ollama. If the box has no GPU, connect Open WebUI to a cloud API too.
- **A team that pays for Claude, GPT and Gemini APIs:** LibreChat, with OAuth2 or LDAP logins.
- **"Ask my PDFs":** AnythingLLM desktop for one person, AnythingLLM Docker for a team.
- **"Ask our company apps":** Onyx, on a machine with 16 GB of RAM to spare.
- **An assistant that also runs workflows:** n8n's starter kit, then add Open WebUI (or use local-ai-packaged).
- **A private Perplexity:** Vane.

## Security and gotchas

- **Never expose Ollama's port directly.** Ollama binds `127.0.0.1:11434` by default, and [its FAQ](https://docs.ollama.com/faq) shows `OLLAMA_HOST=0.0.0.0` to open it to the network, with no authentication step described. Cisco researchers [found 1,139 exposed Ollama instances](https://blogs.cisco.com/security/detecting-exposed-llm-servers-shodan-case-study-on-ollama) in September 2025, and 214 of them answered prompts with no authentication. Keep it on localhost or a private network, and reach it through a VPN or an authenticating reverse proxy.
- **Create the admin account first.** In Open WebUI, the first account to sign up becomes the administrator.
- **Keep chat UIs updated.** [CVE-2025-64496](https://advisories.gitlab.com/pypi/open-webui/CVE-2025-64496/) let a malicious model server run code in Open WebUI users' browsers through the Direct Connections feature; it was fixed in 0.6.35. Only connect model URLs you trust.
- **Change the default secrets.** The n8n kit and LibreChat both start from a `.env.example`; edit the passwords and keys before the stack is reachable by anyone else.
- **Turn off telemetry you don't want.** AnythingLLM's is on by default.
- **Read piped install scripts.** Onyx, LobeHub and LM Studio all offer `curl | bash` installs. They're official, but reading one takes a minute.

## FAQ

### What is the best self-hosted ChatGPT alternative?

For most people, Open WebUI with Ollama. It has the most GitHub stars of any chat UI here (160,268 on December 5, 2026), installs with one Docker command and runs fully offline. LibreChat is the better pick if you mainly use paid APIs from several providers.

### Can I run a ChatGPT-like assistant completely offline?

Yes. Jan, LM Studio, AnythingLLM desktop and Open WebUI with Ollama all run local models with no internet connection after the model download. Open WebUI's README says it is built to run entirely offline, and lists `-e HF_HUB_OFFLINE=1` to stop Hugging Face downloads.

### How much RAM do I need to run a local LLM?

About 8 GB for a 4B model, 16 GB for an 8B to 20B model (OpenAI says gpt-oss-20b runs within 16 GB), and 48 GB or more of VRAM or unified memory for a 70B model, whose Q4 download alone is 43 GB. Add headroom for long context.

### Is Open WebUI still open source?

Its code is public and free to self-host, but since April 2025 the license has a branding clause: deployments with more than 50 end users in 30 days cannot remove the Open WebUI name or logo without permission or an enterprise license. Code from before that change keeps its BSD-3 license.

### Open WebUI vs LibreChat: which should I use?

Open WebUI for local models through Ollama and the easiest setup. LibreChat for teams on several cloud APIs that need LDAP or OAuth logins and an MIT license.

### What happened to LobeChat, Perplexica and GPT4All?

LobeChat was renamed LobeHub and Perplexica was renamed Vane; both repos still get commits. GPT4All has had no release since February 2025 and no commit since May 2025, so I wouldn't start a new setup on it.

Start with Open WebUI and a small model, see what you actually use it for, and only then buy hardware or add the heavier stacks.
