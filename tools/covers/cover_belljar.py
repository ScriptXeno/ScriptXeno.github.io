# Cover for the archived packages post: a taped cardboard parcel kept under a glass bell jar on a museum plinth.
# 910 of 27,130 top npm and PyPI packages with a GitHub repository point to an archived one (23 December 2026).
# Reference direction (2026-12-23): Victorian natural-history cloches, flat 1970s museum posters; drawn for this post.
# Run from tools/covers: python cover_belljar.py, then fussybowerbird check out2/belljar.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Abril+Fatface&family=Mulish:wght@700;800&display=block">'
CSS = """
:root{--wall:#cfe0a8;--floor:#b4c98a;--wine:#5b1526;--wine2:#431019;--wine3:#74203a;--kraft:#d79a55;--kraft2:#b97a38;--kraft3:#eab878;--tape:#f3dcae;--glass:#ffffff;--brass:#e9b93f;--brass2:#a97a17;--paper:#fffaf0;--ink:#3a0d17;--head:"Abril Fatface",serif;--text:"Mulish",sans-serif}
svg{position:absolute;inset:0}
.h{font-family:var(--head);font-size:78px;fill:var(--wine)}.s{font-family:var(--text);font-size:31px;font-weight:600;fill:var(--ink)}
.p{font-family:var(--text);font-size:25px;font-weight:700;fill:var(--ink);text-anchor:middle}.l{font-family:var(--text);font-size:21px;font-weight:700;fill:var(--ink);text-anchor:middle}
"""
body = '''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--wall)"/><rect y="560" width="1200" height="70" fill="var(--floor)"/>
<path d="M716 500H1084V630H716Z" fill="var(--wine)"/><path d="M1040 500H1084V630H1040Z" fill="var(--wine2)"/><rect x="694" y="470" width="412" height="34" rx="4" fill="var(--wine3)"/>
<rect x="782" y="530" width="216" height="66" rx="5" fill="var(--brass)" stroke="var(--brass2)" stroke-width="3"/><text class="p" x="890" y="572">ARCHIVED</text>
<ellipse cx="900" cy="462" rx="178" ry="17" fill="var(--wine2)"/><ellipse cx="900" cy="454" rx="178" ry="17" fill="var(--brass)"/>
<path d="M742 452V230Q742 74 900 74Q1058 74 1058 230V452Q900 474 742 452Z" fill="var(--glass)" fill-opacity=".38"/>
<path d="M802 290L960 290L960 448L802 448Z" fill="var(--kraft)"/><path d="M960 290L1010 262V416L960 448Z" fill="var(--kraft2)"/><path d="M802 290L852 262H1010L960 290Z" fill="var(--kraft3)"/>
<path d="M866 290L914 262H942L896 290V336H866Z" fill="var(--tape)"/>
<rect x="818" y="364" width="126" height="62" rx="3" fill="var(--paper)"/><text class="l" x="881" y="390">your-lib</text><text class="l" x="881" y="415">1.0.0</text>
<path d="M742 452V230Q742 74 900 74Q1058 74 1058 230V452" fill="none" stroke="var(--glass)" stroke-width="7"/><path d="M742 452Q900 474 1058 452" fill="none" stroke="var(--glass)" stroke-width="5"/>
<path d="M768 400V236Q770 140 842 110" fill="none" stroke="var(--glass)" stroke-width="13" stroke-linecap="round"/><path d="M1034 210V320" fill="none" stroke="var(--glass)" stroke-width="7" stroke-linecap="round"/>
<circle cx="900" cy="52" r="21" fill="var(--glass)"/><rect x="889" y="66" width="22" height="12" fill="var(--glass)"/>
<text class="h" x="56" y="142">Is that package</text><text class="h" x="56" y="232">still looked</text><text class="h" x="56" y="322">after?</text>
SUB</svg>'''

SUB = ['Over 900 popular npm and', 'PyPI packages point to an', 'archived repository']

if __name__ == '__main__':
    body = body.replace('SUB', ''.join(f'<text class="s" x="58" y="{406 + 42 * i}">{t}</text>' for i, t in enumerate(SUB)))
    render('belljar', page(FONTS, CSS, body))
