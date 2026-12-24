---
name: free-seo-site-audit
description: Full technical/content SEO audit with prioritized fixes, free, no API keys. Use when auditing indexability, metadata, schema, headings, images or links, or before/after an SEO fix. Original implementation, Python stdlib only.
---

# Free SEO Site Audit

## Purpose
Find every fixable on-page/technical SEO defect, prove each finding from the
actual file or live page, fix in priority order, re-audit. Score is checklist
completion only, never a ranking/traffic promise.

## Inputs
Project folder or live URL; canonical URL owner wants indexed; Search Console
state (verified? sitemap? data days?); honesty facts never to invent.

## Step-by-step
1. Baseline: `python3 ../free-seo-audit-pack/scripts/seo_audit.py <project> --out audit-before.md --json audit-before.json`
2. Indexability gate first: robots.txt blanket Disallow, meta noindex,
   canonical absolute https and equals og:url, sitemap valid XML containing
   canonical, lastmod valid/not future (+1d timezone tolerance).
3. Metadata: single title (~30-60 chars heuristic, not a Google rule), single
   description (~120-160 heuristic), no duplicate metas, lang, viewport,
   favicon, head local assets exist in public/.
4. Social: og:* + twitter:* complete; og:image file really 1200x630.
5. Schema: JSON-LD parses, @id unique, FAQ matches visible Q&A verbatim.
6. Content: single H1, real rendered H2 count, SPA noscript fallback with
   name/role/proof/contact, entity facts consistent everywhere.
7. Images/perf: non-empty alt (multiline-aware), width/height, lazy below
   fold, hero preload, font display=swap.
8. Links/honesty: proof links, rel protection, no fake-proof wording, no
   stale figures from project red-flag list.
9. Verify live: local pass is not live pass. SPA shell = head/noscript carry
   SEO weight. Compare live title/meta/schema/figures vs local.
10. Fix, rebuild, re-audit, save after-report. Negative-test script once:
    break one thing in a copy, confirm FIX is flagged.

## Flaw traps (25 Dec 2026)
Script v1 false-passes fixed in v2 (52 checks): H2 passed on word "Heading",
img regex missed multiline, duplicate metas overwrote, canonical vs og:url
uncompared, sitemap unparsed, FAQ unmatched, llms.txt existence-only.
Never trust 100/100 without negative test. New site = no traffic baseline,
no recovery claims. changefreq/priority ignored by Google.

## Output
PASS/FIX sorted indexability > metadata > schema > content > images,
before/after, files changed, live result, owner-only next steps.
