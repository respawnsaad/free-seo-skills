---
name: free-seo-fix-workflow
description: Turn SEO audit findings into verified code changes like a pull request, without paid tools. Use after free-seo-site-audit, for each FIX item, through deploy and live verification.
---

# Free SEO Fix Workflow

## Purpose
Every finding becomes a small, reviewed, verified change. Nothing ships on
"should work"; live verification closes the loop.

## Step-by-step (per FIX)
1. State: finding, evidence (file/line or live URL), exact change, risk.
2. Smallest change that fixes it. No drive-by redesigns in an SEO fix.
3. Apply. Re-run audit script: that check flips FIX -> PASS, no new FIX.
4. Build + lint (`npm run build`, `npm run lint`). Both must pass.
5. Diff review: read the actual diff; hunt stale figures, typos, drift
   between meta/schema/llms.txt/visible text.
6. Deploy only via owner-approved route. Check access first: dead token /
   logged-out CLI = stop, report exact blocker + browser-upload file list,
   never invent a route or paste credentials.
7. Verify live after deploy: fetch live page, confirm new title/meta/schema/
   figures, sitemap/llms.txt reachable. Record date + result.
8. Rollback = previous file version; keep before-report + diff.
9. Tracker: every flaw logged with severity, status, fix, verification.
   A flaw is closed only by evidence, not by editing.

## Flaw traps
Deploying local-only fixes and calling them live; overwriting a newer remote
without checking its HEAD; uploading audit/zip junk with site files;
auto-merging or auto-deploying client sites; fixing the script to pass
instead of fixing the site (script changes need negative tests).

## Output
Change list, before/after audit, build/lint result, deploy + live proof,
open blockers with exact owner step.
