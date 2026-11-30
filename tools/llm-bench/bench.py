# Local LLM coding benchmark: 12 tasks, unit-tested, temperature 0, thinking off.
# usage: python3 bench.py MACHINE MODEL [--threads N] [--guard]
# Appends one JSON line per task to results/<machine>.jsonl; skips tasks already done (resumable).
import json, os, re, subprocess, sys, tempfile, time, urllib.request
from tasks import TASKS, prompt

API = os.environ.get('OLLAMA_URL', 'http://127.0.0.1:11434')
machine, model = sys.argv[1], sys.argv[2]
threads = int(sys.argv[sys.argv.index('--threads') + 1]) if '--threads' in sys.argv else None
guard = '--guard' in sys.argv
os.makedirs('results', exist_ok=True)
out = f'results/{machine}.jsonl'
done = set()
if os.path.exists(out):
    for l in open(out, encoding='utf-8'):
        r = json.loads(l); done.add((r['model'], r['task']))

def busy():
    # ThinkPad guard: other research, crawls and Lighthouse runs come first.
    if not guard: return None
    ps = subprocess.run(['pgrep', '-af', 'chrome|chromium|lighthouse|shouting-toad|unlighthouse'], capture_output=True, text=True).stdout
    ps = '\n'.join(l for l in ps.splitlines() if 'pgrep' not in l)
    if ps.strip(): return 'busy: ' + ps.splitlines()[0][:80]
    for d in os.listdir(os.path.expanduser('~/studies')):
        p = os.path.expanduser(f'~/studies/{d}/pid')
        if d != 'sx-local-llm' and os.path.exists(p):
            try:
                os.kill(int(open(p).read()), 0); return f'study {d} running'
            except (OSError, ValueError): pass
    mem = {l.split(':')[0]: int(l.split()[1]) for l in open('/proc/meminfo')}
    if mem['MemAvailable'] < 1_500_000: return 'low memory'
    return None

def call(payload, timeout=1800):
    req = urllib.request.Request(API + '/api/chat', json.dumps(payload).encode(), {'Content-Type': 'application/json'})
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())

def unload():
    try: call({'model': model, 'messages': [], 'keep_alive': 0}, 60)
    except Exception: pass

def extract(text):
    m = re.findall(r'```(?:python|py)?\s*\n(.*?)```', text, re.S)
    return max(m, key=len) if m else text

def check(code, tests):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, 't.py'); open(f, 'w', encoding='utf-8').write(code + '\n\n' + tests + '\n')
        try:
            p = subprocess.run([sys.executable, '-I', f], cwd=d, capture_output=True, text=True, timeout=10)
            return p.returncode == 0, (p.stderr or p.stdout)[-300:]
        except subprocess.TimeoutExpired:
            return False, 'timeout'

for t in TASKS:
    if (model, t[0]) in done: continue
    while (why := busy()):
        unload(); print(time.strftime('%H:%M'), 'paused,', why, flush=True); time.sleep(120)
    opts = {'temperature': 0, 'seed': 42, 'num_ctx': 4096}
    if threads: opts['num_thread'] = threads
    t0 = time.time()
    try:
        r = call({'model': model, 'stream': False, 'think': False, 'options': opts,
                  'messages': [{'role': 'user', 'content': prompt(t)}]})
    except Exception as e:
        r = {'error': str(e)[:200]}
    wall = time.time() - t0
    text = (r.get('message') or {}).get('content', '')
    ok, err = check(extract(text), t[3]) if text else (False, r.get('error', 'no output'))
    ns = 1e9
    row = {'machine': machine, 'model': model, 'task': t[0], 'pass': ok, 'err': '' if ok else err,
           'wall_s': round(wall, 2), 'load_s': round(r.get('load_duration', 0) / ns, 2),
           'prompt_tokens': r.get('prompt_eval_count', 0), 'prompt_s': round(r.get('prompt_eval_duration', 0) / ns, 2),
           'gen_tokens': r.get('eval_count', 0), 'gen_s': round(r.get('eval_duration', 0) / ns, 2),
           'tok_per_s': round(r.get('eval_count', 0) / (r.get('eval_duration', 1) / ns), 2) if r.get('eval_duration') else 0,
           'ts': time.strftime('%F %T')}
    open(out, 'a', encoding='utf-8').write(json.dumps(row) + '\n')
    print(time.strftime('%H:%M'), model, t[0], 'PASS' if ok else 'fail', row['tok_per_s'], 'tok/s', row['wall_s'], 's', flush=True)
unload()
