# 6 Free SEO Skills for AI Agents

![6 Free SEO Skills](assets/hero.png)

Skills like these usually sit behind paid tools and paid AI subscriptions. These six are **free and open** — no paid Claude Code, no API key, no subscription needed to run the audit script.

Built and tested on a real portfolio audit: **98/100 (52/53 checks)** after fixes. That score is checklist completion, not a ranking guarantee — real results come from Google Search Console data over time.

## The 6 skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [free-seo-site-audit](skills/free-seo-site-audit/SKILL.md) | 53-check site audit, PASS/FIX priority list |
| 2 | [free-schema-jsonld](skills/free-schema-jsonld/SKILL.md) | Person/WebSite/ProfilePage/FAQ schema, visible content only |
| 3 | [free-geo-ai-search](skills/free-geo-ai-search/SKILL.md) | AI-search citability: entity consistency, llms.txt honest limits |
| 4 | [free-seo-fix-workflow](skills/free-seo-fix-workflow/SKILL.md) | Finding → fix → verified live change |
| 5 | [free-blog-content-score](skills/free-blog-content-score/SKILL.md) | /100 content QA gate before publishing |
| 6 | [programmatic-seo-guardrail](skills/programmatic-seo-guardrail/SKILL.md) | Template pages default NO — spam-update guardrail |

Master pack: [free-seo-audit-pack](skills/free-seo-audit-pack/SKILL.md) with the audit script (Python standard library, no network, no API key).

## Quickstart (2 minutes)

```bash
git clone https://github.com/respawnsaad/free-seo-skills.git
cd free-seo-skills
python3 skills/free-seo-audit-pack/scripts/seo_audit.py /path/to/your-site --out audit.md
```

Open `audit.md` — every check is PASS or FIX, in priority order. Copy any `skills/<name>/` folder into your agent's skills directory to use it with Claude, Cursor, or any AI agent that reads SKILL.md files.

## Who this is for

- Portfolio and small-business sites that need an honest SEO check without a paid tool
- AI-agent users who want SEO skills without a paid Claude Code subscription
- Anyone who wants the checklist, the script, and the caveats in one place

If this saves you a paid subscription, a ⭐ helps other people find it.

## Honest notes

- Original work, adapted from public SEO checklists and Google's own guidance. No third-party code was copied or installed.
- FAQ rich results are not eligible for most portfolio sites; llms.txt is not a Google standard; meta lengths are heuristics. The skills say so plainly.
- Stars and checklists do not guarantee rankings. Verify every finding on the live page.

## Author

Muhammad Saad Ranjha — Rawalpindi, Pakistan
Portfolio: https://respawnsaad.github.io/respawnsaad-portfolio-v2/
GitHub: https://github.com/respawnsaad

MIT License.
