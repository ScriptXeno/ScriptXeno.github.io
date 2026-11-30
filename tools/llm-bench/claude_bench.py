# Same 12 tasks through Claude Code headless (claude -p), one turn each, from an empty temp dir.
# usage: python claude_bench.py MODEL   (e.g. sonnet, haiku)
import json, os, re, shutil, subprocess, sys, tempfile, time
from tasks import TASKS, prompt

def extract(text):  # same as bench.py
    m = re.findall(r'```(?:python|py)?\s*\n(.*?)```', text, re.S)
    return max(m, key=len) if m else text

def check(code, tests):  # same as bench.py
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, 't.py'); open(f, 'w', encoding='utf-8').write(code + '\n\n' + tests + '\n')
        try:
            p = subprocess.run([sys.executable, '-I', f], cwd=d, capture_output=True, text=True, timeout=10)
            return p.returncode == 0, (p.stderr or p.stdout)[-300:]
        except subprocess.TimeoutExpired:
            return False, 'timeout'

model = sys.argv[1]
os.makedirs('results', exist_ok=True)
out = 'results/claude.jsonl'
done = {(json.loads(l)['model'], json.loads(l)['task']) for l in open(out, encoding='utf-8')} if os.path.exists(out) else set()
claude = shutil.which('claude')
for t in TASKS:
    if (model, t[0]) in done: continue
    with tempfile.TemporaryDirectory() as d:
        t0 = time.time()
        p = subprocess.run([claude, '-p', prompt(t), '--model', model, '--output-format', 'json', '--max-turns', '1',
                            '--disallowedTools', 'Bash,Edit,Write,Read,Glob,Grep,WebFetch,WebSearch,NotebookEdit,Task'],
                           cwd=d, capture_output=True, text=True, encoding='utf-8', timeout=600)
        wall = time.time() - t0
    try: r = json.loads(p.stdout)
    except Exception: r = {'result': '', 'error': (p.stderr or p.stdout)[-200:]}
    text = r.get('result') or ''
    ok, err = check(extract(text), t[3]) if text else (False, r.get('error', 'no output'))
    u = r.get('usage') or {}
    row = {'machine': 'cloud', 'model': 'claude-' + model, 'task': t[0], 'pass': ok, 'err': '' if ok else err,
           'wall_s': round(wall, 2), 'api_s': round((r.get('duration_api_ms') or 0) / 1000, 2),
           'gen_tokens': u.get('output_tokens', 0), 'cost_usd': r.get('total_cost_usd'), 'ts': time.strftime('%F %T')}
    open(out, 'a', encoding='utf-8').write(json.dumps(row) + '\n')
    print(model, t[0], 'PASS' if ok else 'fail', row['wall_s'], 's', flush=True)
