#!/usr/bin/env python3
"""Vocab translator: Dave slang/dictation -> technical terms (xQc/Lauren Tan unlock, native).
Usage: translate.py "caption need to be under her seam" [--domain editing]
Deterministic glossary lookup, longest-match first. Unknown = passthrough labeled."""
import json, sys, pathlib
G=json.loads((pathlib.Path(__file__).parent/'glossary.json').read_text())
def translate(text, domain=None):
    low=text.lower(); hits=[]
    domains=[domain] if domain else list(G)
    for d in domains:
        for k,v in sorted(G.get(d,{}).items(), key=lambda x:-len(x[0])):
            if k in low: hits.append((d,k,v))
    return hits
if __name__=='__main__':
    args=[a for a in sys.argv[1:] if not a.startswith('--')]
    dom=None
    if '--domain' in sys.argv: dom=sys.argv[sys.argv.index('--domain')+1]
    text=' '.join(args)
    hits=translate(text,dom)
    if not hits: print(f"UNKNOWN (passthrough, ask/record): {text}")
    for d,k,v in hits: print(f"[{d}] {k!r} -> {v}")
