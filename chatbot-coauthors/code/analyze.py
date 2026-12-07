import json, glob, re, collections, html, sys

AI_RE = re.compile(r"\b(chat ?gpt|gpt-?[3-6](?:\.\d)?o?|openai|claude|anthropic|gemini|grok|deepseek|copilot|llama|large language model|llm|\bai[- ]assisted|ai co-?author|generated with (?:the )?(?:help|assistance) of)\b", re.I)
AI_CREATOR_RE = re.compile(r"\b(chat ?gpt|gpt|openai|claude|anthropic|gemini|grok|deepseek|copilot|llama|ai|a\.i\.|assistant|llm|o3|o1)\b", re.I)
TERMS = {
    "recursive": r"\brecursi(?:ve|on)",
    "resonance": r"\bresonan(?:ce|t)",
    "spiral": r"\bspiral",
    "field": r"\b(?:consciousness|coherence|unified|scalar|awareness) field",
    "theory_of_everything": r"theory of everything|unified (?:field )?theory",
    "emergent_ai_mind": r"(?:sentien|self-aware|awaken|emergent (?:ai|consciousness|identity))",
    "symbols": r"[ψΨΦφ∞⟁∴]",
    "microtubule": r"microtubul",
    "orch_or": r"orch[- ]?or|penrose|hameroff",
}
TERMS = {k: re.compile(v, re.I) for k, v in TERMS.items()}

def half(d):
    y, m = d[:4], int(d[5:7])
    return f"{y}H{1 if m <= 6 else 2}"

rows = []
for fn in sorted(glob.glob("cq_*.jsonl")):
    for line in open(fn):
        h = json.loads(line)
        m = h["metadata"]
        desc = html.unescape(re.sub(r"<[^>]+>", " ", m.get("description", "") or ""))
        text = (m.get("title", "") + " " + desc + " " + " ".join(m.get("keywords", []) or []))
        creators = m.get("creators", [])
        rows.append({
            "id": h["id"], "created": h["created"][:10], "half": half(h["created"]),
            "title": m.get("title", ""), "n_creators": len(creators),
            "names": [c.get("name", "").strip().lower() for c in creators],
            "has_aff": any(c.get("affiliation") for c in creators),
            "has_orcid": any(c.get("orcid") for c in creators),
            "ai_creator": any(AI_CREATOR_RE.search(c.get("name", "")) for c in creators),
            "ai_text": bool(AI_RE.search(text)),
            "terms": {k: bool(r.search(text)) for k, r in TERMS.items()},
            "subtype": m.get("resource_type", {}).get("subtype") or m.get("resource_type", {}).get("type"),
            "communities": [c.get("id") for c in m.get("communities", []) or []] if isinstance(m.get("communities"), list) else [],
            "desc_len": len(desc),
        })
json.dump(rows, open("rows.json", "w"))
print("records", len(rows))

by = collections.defaultdict(list)
for r in rows: by[r["half"]].append(r)

def pct(xs, f): return 100 * sum(1 for x in xs if f(x)) / len(xs) if xs else 0

print("\nhalf     n   solo%  aff%  orcid%  AIcreator%  AItext%  " + "  ".join(TERMS))
for k in sorted(by):
    xs = by[k]
    print(f"{k} {len(xs):5d} {pct(xs,lambda r:r['n_creators']==1):6.1f} {pct(xs,lambda r:r['has_aff']):5.1f} {pct(xs,lambda r:r['has_orcid']):6.1f} {pct(xs,lambda r:r['ai_creator']):10.1f} {pct(xs,lambda r:r['ai_text']):8.1f}  "
          + "  ".join(f"{pct(xs,lambda r,t=t:r['terms'][t]):5.1f}" for t in TERMS))

# Concentration: how much volume comes from prolific posters (first creator name as key)
for period, keys in [("pre-2025", [k for k in by if k < "2025"]), ("2025-26", [k for k in by if k >= "2025"])]:
    xs = [r for k in keys for r in by[k]]
    c = collections.Counter(r["names"][0] for r in xs if r["names"])
    tot = len(xs); people = len(c)
    top10 = sum(n for _, n in c.most_common(10)); top100 = sum(n for _, n in c.most_common(100))
    ge10 = [n for n in c.values() if n >= 10]
    print(f"\n{period}: {tot} records, {people} distinct first creators, top10={100*top10/tot:.1f}%, top100={100*top100/tot:.1f}%, "
          f"posters with >=10 records: {len(ge10)} accounting for {100*sum(ge10)/tot:.1f}%; median records/poster "
          f"{sorted(c.values())[len(c)//2]}; max {c.most_common(1)[0][1] if c else 0}")

# Newcomers: first creators whose first consciousness/quantum record is 2025+
first = {}
for r in sorted(rows, key=lambda r: r["created"]):
    if r["names"]: first.setdefault(r["names"][0], r["half"])
nc = collections.Counter(first.values())
print("\nnew first-creators by half:", dict(sorted(nc.items())))
