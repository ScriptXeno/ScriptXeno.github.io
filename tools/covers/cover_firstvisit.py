# Cover for _posts/2027-01-03-test-first-visit-browser-storage.md: a lab notebook page with the five storage cases.
# Run from tools/covers: python cover_firstvisit.py  (writes out2/test-first-visit-browser-storage*.webp)
from covers import page, render, svg

def firstvisit():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800'
             '&family=IBM+Plex+Mono:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400&display=block">')
    css = """
:root{--paper:oklch(96% .012 230);--grid:oklch(88% .03 230);--ink:oklch(24% .03 255);--muted:oklch(48% .03 255);
 --pass:oklch(52% .14 150);--fail:oklch(56% .2 27);--hi:oklch(90% .14 95);
 --display:"Bricolage Grotesque",sans-serif;--mono:"IBM Plex Mono",monospace;--serif:"Source Serif 4",Georgia,serif}
body{color:var(--ink);font-family:var(--serif);
 background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:30px 30px}
h1{position:absolute;left:60px;top:58px;width:540px;font:800 70px/1 var(--display);letter-spacing:-.025em}
h1 em{font-style:normal;background:linear-gradient(transparent 58%,var(--hi) 58%)}
.sub{position:absolute;left:62px;top:300px;width:470px;font:400 24px/1.4 var(--serif);color:var(--muted)}
.err{position:absolute;left:62px;bottom:62px;font:500 17px var(--mono);color:var(--fail);border-left:4px solid var(--fail);padding:8px 14px;background:var(--paper)}
.ver{position:absolute;left:62px;bottom:122px;display:flex;align-items:center;gap:10px;font:500 16px var(--mono);color:var(--muted)}
.card{position:absolute;left:640px;top:54px;width:508px;background:oklch(99% .004 230);border:2px solid var(--ink);box-shadow:8px 8px 0 var(--ink)}
.card h3{font:600 15px var(--mono);padding:14px 18px;border-bottom:2px solid var(--ink);display:flex;justify-content:space-between}
.card h3 span{color:var(--muted);font-weight:400}
.r{display:grid;grid-template-columns:34px 1fr 150px;align-items:center;gap:12px;padding:15px 18px;border-bottom:1px dashed var(--grid)}
.r:last-child{border-bottom:0}
.r b{font:600 22px var(--mono);text-align:center}
.r .c{font:600 19px var(--display)}
.r .c small{display:block;font:400 14px var(--mono);color:var(--muted);margin-top:3px}
.r .v{font:500 14px var(--mono);text-align:right}
.ok b,.ok .v{color:var(--pass)} .no b,.no .v{color:var(--fail)}
.no{background:oklch(96% .03 27)}
"""
    rows = [('ok', '✓', 'Returning visitor', 'seeded ["Existing task"]', '1 saved task'),
            ('no', '✗', 'First visit, old code', 'key absent → null', 'page error'),
            ('ok', '✓', 'First visit, fixed', 'key absent → []', 'empty state'),
            ('ok', '✓', 'Malformed JSON', '"{not JSON"', 'kept, editor off'),
            ('ok', '✓', 'Old schema', '{tasks:[…]}', 'kept, editor off')]
    rs = ''.join(f'<div class="r {k}"><b>{m}</b><div class="c">{c}<small>{s}</small></div><div class="v">{v}</div></div>'
                 for k, m, c, s, v in rows)
    body = f"""<h1>Test the <em>first visit</em>, not just the demo</h1>
<div class="sub">A Playwright lab for coding agents: empty, returning and unreadable browser storage, tested separately.</div>
<div class="ver">{svg("playwright", 26, "var(--muted)")} Playwright 1.65 · Chrome 158</div>
<div class="err">TypeError: Cannot read properties of null (reading 'map')</div>
<div class="card"><h3>first-visit.cjs<span>5 isolated contexts</span></h3>{rs}</div>"""
    return page(fonts, css, body)

if __name__ == '__main__':
    render('test-first-visit-browser-storage', firstvisit())
