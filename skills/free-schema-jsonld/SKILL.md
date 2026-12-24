---
name: free-schema-jsonld
description: Valid Person, WebSite, ProfilePage and FAQPage JSON-LD structured data. Use when adding or fixing schema markup for a personal portfolio or profile page. Visible content only, no rich-result promises.
---

# Free Schema JSON-LD

## Purpose
One @graph script machines can parse without guessing, describing only what
a human can see on the page.

## Step-by-step
1. Person: @id canonical#saad (stable fragment), name, url, image, jobTitle,
   email, PostalAddress locality/region/postal/country, knowsAbout real
   skills only, sameAs real profiles only.
2. WebSite: @id #website, url, name, inLanguage, publisher -> Person @id.
3. ProfilePage: @id #profilepage, isPartOf WebSite, about + mainEntity ->
   Person, dateModified = real edit date (local timezone; +1d vs UTC ok).
4. FAQPage: only when Q&A visible on page; every question AND answer must
   match visible text verbatim (script-checked against src). Google FAQ
   rich results are restricted mainly to gov/health authority sites since
   2023: markup is for machine understanding, never promise the rich result.
5. Validate: JSON parses, @id unique, no duplicate nodes, URLs absolute
   https on canonical domain. Online: Rich Results Test / schema validator.
6. Cross-check every field against visible page + llms.txt + meta. Drift
   (old figures, old role, dead link) = defect, fix same day.
7. Never invent ratings, reviews, prices, employers, awards, alumniOf.

## Flaw traps
FAQ schema without visible FAQ (spam risk), Person image pointing at a
social card instead of a portrait (acceptable, note it), stale dateModified,
sameAs to deleted/renamed profiles, knowsAbout claiming unheld skills
(e.g. networking for Saad: explicitly not claimed).

## Output
@graph block, validation result, field-vs-page consistency table.
