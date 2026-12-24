---
name: programmatic-seo-guardrail
description: Decide whether template/programmatic SEO pages are safe to build. Use before generating city, service or comparison page sets. Default answer for a one-page portfolio is no.
---

# Programmatic SEO Guardrail

## Purpose
Template pages at scale are the fastest route to a spam-update hit when
pages are thin. This gate decides with evidence, default NO.

## Decision steps
1. Unique real data per page? (inventory, prices, availability, results)
   Same text with city/name swapped = NO.
2. Unique search intent per page, proven by Search Console or keyword data,
   not assumed? No baseline data = NO, collect 28 days first.
3. Each page useful standalone to a human who lands on it? If owner would
   not send it to a customer, NO.
4. Internal-link value and crawl budget sane for site size? One-page
   portfolio spawning 50 templates = NO.
5. Maintenance owner + update cadence named? Stale template pages rot.
6. All five yes: pilot 5 pages, measure indexation/impressions 28 days,
   then scale. Any no: build one strong page instead.

## Saad rule
Portfolio v2: DO NOT use. Revisit only for a client with real inventory/
data and a Search Console baseline. Never sell programmatic pages as
guaranteed traffic.

## Flaw traps
AI-spun uniqueness, fake local presence (cities not served), doorway pages,
schema on pages with no visible matching content, scaling before pilot data.

## Output
Yes/no with the five answers evidenced, pilot plan or single-page alternative.
