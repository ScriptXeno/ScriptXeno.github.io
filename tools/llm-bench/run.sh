#!/bin/bash
# sx-local-llm (2026-11-30, for scriptxeno's "local LLM for coding" post): how small local models do on an old
# CPU-only laptop. Ollama runs in a capped scope so the hub's other work always wins: 2 of 4 threads
# (CPUQuota=200%), 5 GB memory, no swap, nice 19, one model at a time on port 11435. bench.py pauses whenever a
# crawl, a study or a Lighthouse/Chrome run is active, or available memory drops under 1.5 GB. Resumable.
set -u
cd "$(dirname "$0")"
D=$PWD; V=v0.40.19
export OLLAMA_HOST=127.0.0.1:11435 OLLAMA_MODELS=$D/models OLLAMA_NUM_PARALLEL=1 OLLAMA_MAX_LOADED_MODELS=1 OLLAMA_KEEP_ALIVE=2m
export OLLAMA_URL=http://127.0.0.1:11435
until getent hosts example.com >/dev/null; do sleep 60; done
if [ ! -x opt/bin/ollama ]; then
  mkdir -p opt && curl -fL --retry 5 -C - -o ollama.tar.zst "https://github.com/ollama/ollama/releases/download/$V/ollama-linux-amd64.tar.zst" \
    && tar --zstd -xf ollama.tar.zst -C opt && rm -f ollama.tar.zst
  rm -rf opt/lib/ollama/cuda_* opt/lib/ollama/rocm* 2>/dev/null   # no GPU here
fi
mkdir -p results
for M in qwen3.5:0.8b qwen2.5-coder:1.5b qwen2.5-coder:3b qwen3.5:2b qwen3.5:4b; do
  n=$(grep -c "\"model\": \"$M\"" results/thinkpad.jsonl 2>/dev/null); [ "${n:-0}" -ge 12 ] && continue
  while pgrep -af 'chrome|chromium|lighthouse|shouting-toad' | grep -v pgrep >/dev/null; do echo "$(date '+%F %H:%M') waiting for other work"; sleep 120; done
  systemctl --user stop sxllm-serve.scope 2>/dev/null
  systemd-run --user --scope --unit=sxllm-serve -p MemoryMax=5G -p MemorySwapMax=0 -p CPUQuota=200% \
    nice -n 19 opt/bin/ollama serve >> serve.log 2>&1 &
  for i in $(seq 1 60); do curl -s $OLLAMA_URL/api/version >/dev/null && break; sleep 2; done
  echo "$(date '+%F %H:%M') pulling $M"; nice -n 19 opt/bin/ollama pull "$M" >> pull.log 2>&1
  echo "$(date '+%F %H:%M') benchmarking $M"
  nice -n 19 python3 bench.py thinkpad "$M" --threads 2 --guard
  cg=$(systemctl --user show -p ControlGroup --value sxllm-serve.scope)
  echo "{\"model\": \"$M\", \"peak_mem_mb\": $(( $(cat /sys/fs/cgroup$cg/memory.peak 2>/dev/null || echo 0) / 1048576 ))}" >> results/thinkpad-mem.jsonl
  systemctl --user stop sxllm-serve.scope
done
echo "$(date '+%F %H:%M') sx-local-llm done"; touch DONE
