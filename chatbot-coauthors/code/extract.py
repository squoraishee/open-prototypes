import sys,glob,re,json
from pypdf import PdfReader
AI=re.compile(r"(chat ?gpt|gpt-?\d|openai|\bclaude\b|anthropic|gemini|\bgrok\b|deepseek|copilot|large language model|\bllms?\b|language model|\bA\.?I\.? (?:assist|tool|model|collaborat|co-?author|partner|system)|artificial intelligence)",re.I)
out={}
for fn in sorted(glob.glob("pdfs/*.pdf")):
    try:
        r=PdfReader(fn); t=" ".join((p.extract_text() or "") for p in r.pages[:80])
    except Exception as e:
        out[fn]={"err":str(e)}; continue
    t=re.sub(r"\s+"," ",t)
    hits=[t[max(0,m.start()-160):m.end()+160] for m in AI.finditer(t)][:8]
    out[fn]={"chars":len(t),"pages":len(r.pages),"hits":hits}
json.dump(out,open("pdf_hits.json","w"),indent=1)
