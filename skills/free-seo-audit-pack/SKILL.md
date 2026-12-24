---
name: free-seo-audit-pack
description: Master pack of 6 free SEO skills (site audit, GEO/AI-search, schema JSON-LD, fix workflow, blog content score, programmatic guardrail) with a Python-stdlib audit script. Use for SEO work without paid Claude Code or third-party repos. Original implementation, no third-party code.
---

# Free SEO Audit Pack (no paid Claude)

## Security rule (non-negotiable)
Never install/run third-party SEO repos, install scripts or MCP servers
without reading code first: license, dependencies, network calls, credential
access, postinstall scripts. Stars are not safety. Default: this pack's
stdlib script, zero network, zero keys. See references/SECURITY-REVIEW.md.

## The 6 skills, in order of use
1. `free-seo-site-audit` — find defects, 52-check script, PASS/FIX priority.
2. `free-schema-jsonld` — Person/WebSite/ProfilePage/FAQPage, visible only.
3. `free-geo-ai-search` — entity consistency, llms.txt, answer-shaped FAQ.
4. `free-seo-fix-workflow` — finding to verified live change, tracker.
5. `free-blog-content-score` — /100 editorial QA gate before publishing.
6. `programmatic-seo-guardrail` — template-page gate, default NO.

## Run
`python3 scripts/seo_audit.py <project> --out audit.md --json audit.json`
Score = checklist completion only, never ranking/traffic promise.
Script v2 (25 Dec 2026): duplicate-meta, canonical=og:url, sitemap XML +
lastmod, robots blanket-block, FAQ verbatim vs src, @id unique, head assets
exist, llms.txt content, multiline img alt, real H2 count. Negative-test
after any script change: break one thing in a copy, confirm FIX flags.

## Order of work
Search Console verify + sitemap first, indexability, metadata/schema, GEO,
content proof, deploy + live verify, 28 days data, re-audit. Verify every
finding on the live page; local pass is not live pass. Track every flaw to
closure by evidence (see portfolio seo-audit FLAWS-TRACKER.md pattern).

## GitHub discoverability (added 25 Dec 2026, researched)
Before uploading any repo: About <=350 chars front-loaded, Website canonical,
20 topics max (category+ecosystem+problem), README first screen = what/who/
proof/quickstart command, social preview 1280x640 <1MB, LICENSE+CONTRIBUTING+
CHANGELOG, tagged release with zip for one-click download, Discussions on,
profile pins max 6. No star/ranking guarantees, no keyword stuffing.
Distribution: LinkedIn post with real proof, awesome-list PRs one at a time
after reading rules, genuine external PRs (daily cap). Verify live after upload.
