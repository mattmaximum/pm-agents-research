# Program Agents, With Memory — idea briefs (research project)

A one-researcher-and-one-agent research project, compiled Dec 20, 2026, answering one question: **is there a defensible SaaS product in AI agents for technical program management, PMO work, and engineering teams — with persistent memory as the core idea — and which three shapes of it are strongest?** It contains no product, no customers, and no revenue claims: it is an evidence trail (what I could trace back to a source, with dates and confidence labels) plus ten idea briefs — three to chase, one kept as its shadow, and six extension briefs added after the original shortlist — written as validation pages, not marketing.

**Live site (no login, no tracking):** https://mattmaximum.github.io/pm-agents-research/

## What's in the repo
- `index.html` — the problem space (agent memory vs program memory) and entry points to the four idea briefs.
- `idea-program-memory.html` — **Backmatter**, the program memory ledger (decisions/commitments/assumptions kept current and cited).
- `idea-incident-memory.html` — **Round Two**, postmortem follow-through with recurrence memory.
- `idea-delivery-history.html` — **Baserate**, the team's delivery track record (estimate-vs-actual memory).
- `idea-escalation-memory.html` — **Escalation Memory** (#5, extension, provisional 22/30): the escalation queue as memory — pattern, resolution history, earlier alarm.
- `idea-toolchain-memory.html` — **Toolchain Memory** (#6, extension, provisional 20/30): the metered machine stack as a dependency graph — tools, credits, access, quotas.
- `idea-handoff-memory.html` — **Handoff Memory** (#7, extension, provisional 20/30): who knew what, and the maintained handoff artifact for inheriting or leaving a program.
- `idea-obligation-memory.html` — **Obligation Memory** (#8, extension, provisional 19/30): the delivery half of promise memory — plans vs contractual commitments, across engagements.
- `idea-risk-memory.html` — **Risk Memory** (#9, extension, provisional 21/30): the prediction ledger — assumptions and risks as testable claims, outcomes as evidence, calibration over time.
- `idea-transaction-memory.html` — **Transaction Memory** (#10, extension, provisional 19/30): persistent deal memory across sign-to-close, IMO wind-down and BAU.
- `idea-dependency-broker.html` — **The Dependency Broker** (shadow brief, 21/30): cross-team promise memory. It scored with the shortlist but stayed a *shadow* — its ledger overlaps Backmatter's, so it reads as that idea's replacement, not a fourth product.
- `compare.html` — the ideas side by side, with the scoring rubric and the reasoning a skeptic should push back on.
- `report.html` / `REPORT.md` — the full report: landscape, pain evidence, the 14-idea long list, deep dives, the one-week validation plan, assumptions/decisions, and the source list with access dates.
- `assets/style.css` — the (only) stylesheet. System fonts, no frameworks, no JS, no cookies, no analytics.
- `scripts/` — the small scripts that render `report.html` from `REPORT.md` and run the local site checks (link/width checks against a local server); run via `python3 scripts/build_report.py` and `python3 scripts/check_site.py`. (Generated screenshots under `build/` are gitignored.)

## About the pages
- Product names are **working names**, checked only by quick search for obvious collisions — not a trademark clearance.
- Every price on the site is a **pricing hypothesis**, labeled as one; nothing has been validated with a buyer.
- The **"Request early access" / "Open feedback issue" links are not a signup form.** They open a prefilled GitHub issue in this repo because this is a validation site with no backend and I would rather have three honest sentences of pushback from you than a mailing list. If you'd use or fund one of these ideas, I want to hear it; if you'd never pay, that teaches me more.
- **Known gaps** (as of first publication, Dec 20, 2026): (1) the delegated research-sweep pipeline failed at startup (model config 404) — the sweeps I wanted to delegate ran solo, so some competitor/review quotes rest on single sources and would get a second look before a real pitch; (2) three Reddit quotes I mined early on can no longer be re-opened on Reddit itself (anonymous reads blocked) — two were later recoverable verbatim via a search-engine cache (two unnamed forum threads — handles deliberately not listed); all three stay illustrative, non-load-bearing, flagged in `REPORT.md` §2/§4; (3) the PM/McKinsey market figures in the report are secondary citations with that flag attached; (4) the "market-size proxy" survey bands (40% risk/dependency; 38-42% cross-project) are used as proxies, not verified demand, and are labeled as such wherever they appear; (5) mobile widths: after the final fix, no page scrolls sideways at 390px (the two wide tables in the report scroll *inside* their own wrappers, and long URLs wrap — verified on the live site at 390 and 1280 before the freeze).
