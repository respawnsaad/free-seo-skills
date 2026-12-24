#!/usr/bin/env python3
"""Free local SEO/GEO audit. Python stdlib only. No network, no third-party code.
Usage: seo_audit.py PROJECT_DIR [--out report.md] [--json report.json]
Checks index.html head, public/ robots+sitemap+llms, JSON-LD validity,
src/ headings/alt/links, and honesty red-flags. Score is a checklist
completion score, NOT a ranking prediction."""
import argparse, json, re, sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from html.parser import HTMLParser

class Head(HTMLParser):
    def __init__(self):
        super().__init__(); self.metas={}; self.meta_counts={}; self.links={}; self.title=""; self._t=False
        self.jsonld=[]; self._j=False; self._buf=""; self.lang=""; self.noscript=""
        self._n=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="html": self.lang=a.get("lang","")
        if tag=="meta":
            k=a.get("name") or a.get("property") or a.get("charset") or ""
            if k:
                k=k.lower(); self.meta_counts[k]=self.meta_counts.get(k,0)+1
                self.metas.setdefault(k,a.get("content",""))
        if tag=="link" and a.get("rel"): self.links[a["rel"].lower()]=a.get("href","")
        if tag=="title": self._t=True
        if tag=="script" and a.get("type")=="application/ld+json": self._j=True; self._buf=""
        if tag=="noscript": self._n=True
    def handle_endtag(self,tag):
        if tag=="title": self._t=False
        if tag=="script" and self._j: self.jsonld.append(self._buf); self._j=False
        if tag=="noscript": self._n=False
    def handle_data(self,d):
        if self._t: self.title+=d
        if self._j: self._buf+=d
        if self._n: self.noscript+=d

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("project")
    ap.add_argument("--out"); ap.add_argument("--json",dest="json_out")
    args=ap.parse_args(); root=Path(args.project).expanduser()
    idx=root/"index.html"; pub=root/"public"
    if not idx.exists(): print(f"FAIL no index.html in {root}"); return 2
    html=idx.read_text(errors="ignore"); h=Head(); h.feed(html)
    src=""
    for p in (root/"src").rglob("*"):
        if p.suffix in {".tsx",".ts",".jsx",".js",".html"}: src+=p.read_text(errors="ignore")+"\n"
    checks=[]
    def c(cat,name,ok,detail,fix=""):
        checks.append({"category":cat,"check":name,"pass":bool(ok),"detail":detail,"fix":fix})
    # Technical / head
    c("Technical","lang attribute",bool(h.lang),h.lang or "missing",'Add <html lang="en">')
    c("Technical","title present 30-60 chars",30<=len(h.title.strip())<=60,f"{len(h.title.strip())} chars: {h.title.strip()}")
    d=h.metas.get("description","")
    c("Technical","meta description 120-160 chars",120<=len(d)<=160,f"{len(d)} chars","Trim/expand to 120-160, honest, keyword-natural")
    c("Technical","canonical absolute https",h.links.get("canonical","").startswith("https://"),h.links.get("canonical","missing"))
    c("Technical","robots meta indexable","noindex" not in h.metas.get("robots","").lower(),h.metas.get("robots","(default index)"))
    c("Technical","viewport",bool(h.metas.get("viewport")),h.metas.get("viewport","missing"))
    c("Technical","favicon",bool(h.links.get("icon")),h.links.get("icon","missing"))
    robots=(pub/"robots.txt")
    c("Technical","robots.txt + sitemap line",robots.exists() and "Sitemap:" in robots.read_text(errors="ignore"),
      "present" if robots.exists() else "missing")
    sm=(pub/"sitemap.xml"); smt=sm.read_text(errors="ignore") if sm.exists() else ""
    c("Technical","sitemap.xml with canonical URL",bool(smt) and h.links.get("canonical","x") in smt,"present" if smt else "missing")
    c("Technical","sitemap lastmod","<lastmod>" in smt,"present" if "<lastmod>" in smt else "missing","Add <lastmod>YYYY-MM-DD</lastmod>")
    # Social
    for k in ["og:title","og:description","og:type","og:url","og:image","og:image:alt","og:site_name","og:locale"]:
        c("Social",k,bool(h.metas.get(k)),h.metas.get(k,"missing")[:90])
    for k in ["twitter:card","twitter:title","twitter:description","twitter:image","twitter:image:alt"]:
        c("Social",k,bool(h.metas.get(k)),h.metas.get(k,"missing")[:90])
    c("Social","og:image 1200x630 declared",h.metas.get("og:image:width")=="1200" and h.metas.get("og:image:height")=="630",
      f"{h.metas.get('og:image:width')}x{h.metas.get('og:image:height')}")
    # Schema
    types=[]; valid=True
    for block in h.jsonld:
        try:
            data=json.loads(block)
            nodes=data.get("@graph",[data]) if isinstance(data,dict) else data
            for n in nodes:
                if isinstance(n,dict) and n.get("@type"):
                    t=n["@type"]; types.extend(t if isinstance(t,list) else [t])
        except Exception as e: valid=False; types.append(f"INVALID:{e}")
    c("Schema","JSON-LD parses",valid and bool(h.jsonld),", ".join(types) or "none")
    for t in ["Person","WebSite","ProfilePage"]:
        c("Schema",f"{t} schema",t in types,t if t in types else "missing")
    c("Schema","FAQPage schema neutral (absent ok, visible-only if present)",True,
      "present" if "FAQPage" in types else "missing","Only if FAQ text is visible on page; no rich-result guarantee")
    # Content / GEO
    c("Content","single H1 in app","<h1" in src and src.count("<h1")==1,f"{src.count('<h1')} in src")
    h2_count=src.count("<Heading ")+max(0,src.count("<h2")-1)  # Heading component renders one h2; its definition is the -1
    c("Content","H2 sections >=4",h2_count>=4,f"{h2_count} rendered h2 (Heading usages + literal)")
    c("Content","noscript fallback with identity+links",len(h.noscript)>200 and "href=" in html.split("<noscript>")[-1].split("</noscript>")[0],
      f"{len(h.noscript)} chars","SPA: noscript must carry name, role, proof links, contact")
    c("GEO/AI-search","llms.txt factual summary",(pub/"llms.txt").exists(),
      "present" if (pub/"llms.txt").exists() else "missing","Add public/llms.txt: who, proof, services, contact. No ranking guarantee")
    c("GEO/AI-search","entity facts in head (name/role/place)",
      all(x in html for x in ["Muhammad Saad Ranjha","Android","Rawalpindi"]) if "Saad" in html else len(d)>80,
      "name+role+place in title/meta/schema")
    # Images / perf hints
    imgs=re.findall(r"<img\b.*?(?:/>|>)",src,re.S)
    c("Images","all img have non-empty alt",
      all(re.search(r'alt=("[^"]+"|\{[^}]+\})',i) for i in imgs),f"{len(imgs)} img tags (multiline-aware)")
    c("Images","img width/height (CLS)",
      all(re.search(r'\bwidth[=:]',i) and re.search(r'\bheight[=:]',i) for i in imgs),"declared on img tags")
    c("Images","below-fold lazy loading","loading=\"lazy\"" in src,"lazy present" if "lazy" in src else "missing")
    c("Performance","hero image preload","preload" in html and "image" in html,"preload link")
    c("Performance","font display=swap","display=swap" in html,"Google Fonts swap")
    # Links / honesty
    ext=re.findall(r'href="(https?://[^"]+)"',src+html)
    c("Links","external proof links present",len(ext)>=3,f"{len(ext)} external hrefs")
    c("Links","new-tab rel protection","noreferrer" in src or "noopener" in src,"rel=noreferrer/noopener")
    bad=[w for w in ["#1 ","best in","guaranteed results","100% success"] if w in src.lower()]
    c("Honesty","no fake-proof wording",not bad,(", ".join(bad) or "clean")+" (manual verify claims)")
    stale="120–150" in src or "120-150" in src
    c("Honesty","no stale patient figures",not stale,
      "STALE 120-150 found" if stale else "clean","Use corrected: 500-1,000 attended incl. enquiries; 150-200 verified doctor-visit approvals daily")
    # --- v2 strict checks (false-pass guards) ---
    dup=[k for k,v in h.meta_counts.items() if v>1]
    c("Technical","no duplicate meta tags",not dup,", ".join(dup) or "none")
    c("Technical","canonical equals og:url",
      bool(h.links.get("canonical")) and h.links.get("canonical")==h.metas.get("og:url"),
      f"canonical={h.links.get('canonical')} og:url={h.metas.get('og:url')}")
    try:
        ET.fromstring(smt); sm_ok=True
    except Exception: sm_ok=False
    c("Technical","sitemap is valid XML",sm_ok,"parsed" if sm_ok else "INVALID XML")
    lm=re.search(r"<lastmod>(\d{4}-\d{2}-\d{2})</lastmod>",smt)
    lm_ok=False
    if lm:
        try: lm_ok=(date.fromisoformat(lm.group(1))-date.today()).days<=1  # +1d timezone tolerance (PKT ahead of UTC)
        except ValueError: lm_ok=False
    c("Technical","sitemap lastmod valid, not future",lm_ok,lm.group(1) if lm else "missing/bad")
    rt=robots.read_text(errors="ignore") if robots.exists() else ""
    c("Technical","robots.txt does not block site","Disallow: /\n" not in rt+"\n" and "Disallow: / " not in rt,
      "no blanket Disallow" )
    # FAQ schema must match visible FAQ text in src verbatim
    faq_nodes=[]
    for block in h.jsonld:
        try:
            data=json.loads(block); nodes=data.get("@graph",[data]) if isinstance(data,dict) else data
            faq_nodes += [n for n in nodes if isinstance(n,dict) and n.get("@type")=="FAQPage"]
        except Exception: pass
    faq_mismatch=[]
    for n in faq_nodes:
        for q in n.get("mainEntity",[]):
            if q.get("name","") not in src: faq_mismatch.append(q.get("name","?")[:40])
            ans=(q.get("acceptedAnswer") or {}).get("text","")
            if ans and ans not in src: faq_mismatch.append("answer:"+ans[:40])
    c("Schema","FAQ schema matches visible FAQ verbatim",not faq_mismatch,
      "; ".join(faq_mismatch) or "all Q&A found in src")
    ids=[]
    for block in h.jsonld:
        try:
            data=json.loads(block); nodes=data.get("@graph",[data]) if isinstance(data,dict) else data
            ids += [n["@id"] for n in nodes if isinstance(n,dict) and n.get("@id")]
        except Exception: pass
    c("Schema","schema @id values unique",len(ids)==len(set(ids)),f"{len(ids)} ids")
    # local assets referenced in head must exist in public/
    missing=[]
    for href in list(h.links.values())+[h.metas.get("og:image","")]:
        if not href: continue
        name=href.rstrip("/").split("/")[-1]
        if name and "." in name and not (pub/name).exists() and "fonts.g" not in href:
            missing.append(name)
    c("Technical","head local assets exist in public/",not missing,", ".join(missing) or "all present")
    llms=(pub/"llms.txt").read_text(errors="ignore") if (pub/"llms.txt").exists() else ""
    c("GEO/AI-search","llms.txt has proof links + contact",
      llms.count("https://")>=3 and "@" in llms,f"{llms.count('https://')} links")
    canon=h.links.get("canonical","")
    subpath=canon.split("://",1)[-1].split("/",1)[-1].strip("/") if "://" in canon else ""
    c("Technical","robots.txt at domain root (subpath sites: submit sitemap in Search Console)",
      not subpath, "subpath canonical: project robots.txt ignored by crawlers" if subpath else "root site")
    passed=sum(x["pass"] for x in checks); total=len(checks)
    score=round(100*passed/total)
    result={"project":str(root),"score":score,"passed":passed,"total":total,"checks":checks,
            "note":"Checklist completion only. Not a ranking/traffic prediction. Verify live + Search Console."}
    lines=[f"# SEO/GEO audit — {root.name}","","**Score (checklist completion): "
           f"{score}/100 ({passed}/{total})**","","> Not a ranking prediction. Verify live page + Google Search Console.",""]
    cat=""
    for x in checks:
        if x["category"]!=cat: cat=x["category"]; lines+=["",f"## {cat}",""]
        lines.append(f"- [{'PASS' if x['pass'] else 'FIX'}] **{x['check']}** — {x['detail']}"
                     +(f" → {x['fix']}" if not x["pass"] and x["fix"] else ""))
    md="\n".join(lines)+"\n"
    if args.out: Path(args.out).write_text(md)
    if args.json_out: Path(args.json_out).write_text(json.dumps(result,indent=2))
    print(md); return 0
if __name__=="__main__": sys.exit(main())
