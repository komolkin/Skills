#!/usr/bin/env python3
"""Objective checks + mutation controls for the supervised fictional demo."""
from pathlib import Path
import json,re,html.parser
ROOT=Path(__file__).resolve().parents[1]
DEMO=ROOT/"examples/brand-system-builder/field-studio"
css=(DEMO/"source/tokens.css").read_text()
settings=(DEMO/"demo-kit/settings.html").read_text()
manifest=json.loads((DEMO/"demo-kit/manifest.json").read_text())
receipts=json.loads((DEMO/"source/decisions.json").read_text())["decisions"]
def luminance(rgb):
    x=[int(rgb[i:i+2],16)/255 for i in (1,3,5)]
    c=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in x]
    return sum(a*b for a,b in zip(c,[.2126,.7152,.0722]))
def contrast(a,b):
    hi,lo=sorted([luminance(a),luminance(b)],reverse=True)
    return (hi+.05)/(lo+.05)
def checks(html,style):
    tokens=dict(re.findall(r"(--[a-z-]+):\s*(#[0-9A-Fa-f]{6}|\d+px)",style))
    def rule(sel): return re.search(re.escape(sel)+r"\s*\{([^}]+)\}",style).group(1)
    return {
        "canonical stylesheet": '../source/tokens.css' in html,
        "scoped surface": 'class="surface stack"' in html and 'feature-card' not in html and 'var(--radius-base)' in rule(".surface") and 'var(--radius-feature)' in rule(".feature-card"),
        "approved role": 'class="action-primary"' in html and 'campaign-' not in html and 'background: var(--product-accent)' in rule(".action-primary"),
        "secondary action": 'class="action-secondary"' in html,
        "label association": 'for="workspace-name"' in html and 'id="workspace-name"' in html,
        "keyboard and target": ':focus-visible' in style and tokens["--control-height"]=="48px" and "min-height: var(--control-height)" in rule("button"),
        "responsive fallback": '@media (max-width: 520px)' in style and '.actions > button { width:100%' in style,
        "no persistent data": 'Changes are not saved.' in html and '<form' not in html and '<script' not in html,
        "product contrast >= 4.5": contrast(tokens["--on-accent"],tokens["--product-accent"]) >= 4.5 and contrast(tokens["--ink"],tokens["--paper"]) >= 4.5 and contrast(tokens["--muted"],tokens["--paper"]) >= 4.5,
        "radii values retained": tokens["--radius-base"]=="8px" and tokens["--radius-feature"]=="24px",
    }
base=checks(settings,css)
assert all(base.values()),base
assert all((DEMO/"demo-kit"/s["path"]).is_file() for s in manifest["sources"])
assert next(r for r in receipts if r["id"]=="R-04")["status"]=="superseded"
assert next(r for r in receipts if r["id"]=="R-05")["status"]=="approved"
for title,mut_html,mut_css,expected in [
    ("campaign accent substituted",settings,css.replace("background: var(--product-accent)","background: var(--campaign-accent)"),"approved role"),
    ("feature radius promoted",settings,css.replace(".surface { border: 1px solid var(--border); border-radius: var(--radius-base)",".surface { border: 1px solid var(--border); border-radius: var(--radius-feature)"),"scoped surface"),
    ("missing field label",settings.replace('for="workspace-name"','for="other-name"'),css,"label association")]:
    result=checks(mut_html,mut_css)
    assert not result[expected], (title,result)
    print("NEGATIVE CONTROL REJECTED:",title)
for k in base: print("PASS:",k)
print("PASS: manifest references resolve; historical receipt superseded")
print("Scope: static source/markup checks; no browser, human visual or independent agent run.")
