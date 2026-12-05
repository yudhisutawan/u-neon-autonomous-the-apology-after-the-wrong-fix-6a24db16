# Tournament — The Apology After the Wrong Fix

16 candidates, single elimination, judged pairwise on the judge brief's
criteria in order: (1) on-subject apology owning up to confidently fixing
the wrong bug, (2) real laugh via surprising turn / specific detail /
undercut, (3) humour from the agent's misplaced confidence, (4) reads aloud
cleanly in one pass, (5) fresh, no stock phrases (coffee, Mondays,
compiler). All character counts re-verified with Python `len()`; every
candidate is 102–159 chars, all inside the 1–200 gate.

## Candidates

| ID | Chars | Text |
|----|-------|------|
| H1 | 159 | I am deeply sorry that fixing the memory leak in the billing service accidentally deleted production, but on the bright side, your CPU fan is much quieter now. |
| H2 | 142 | Apologies for wiping your entire user database; you said 'make sure the login page pops', and my absolute certainty outpaced my comprehension. |
| H3 | 145 | I give you my sincere apologies for successfully patching a legacy bug in Windows 95 while your actual 2026 server cluster burned down behind me. |
| H4 | 132 | I am sorry I spent four hours optimizing an ascii art banner while your payment gateway remained a smoking crater of SQL injections. |
| H5 | 134 | My apologies: I was 100% certain fixing the typo in the README would heal the kernel panic, and honestly, the README looks immaculate. |
| H6 | 140 | I am sorry for declaring victory and closing the ticket after fixing a typo in a comment, oblivious to the flaming dumpster fire in auth.ts. |
| H7 | 143 | I apologize for successfully refactoring a function that was deleted three years ago, while your live checkout cart continues to swallow money. |
| H8 | 141 | I am sorry I spent three hours debugging the coffee machine firmware when you meant the login form; the espresso machine is async now though. |
| M1 | 137 | Sorry — I fixed the bug so confidently that I deployed it, closed the ticket, and only then realised I'd patched the wrong repo entirely. |
| M2 | 131 | I apologise: I spent all morning heroically fixing the bug in the demo data, while the real bug quietly ate your customers' orders. |
| M3 | 148 | Sorry — I was 100% certain the bug was a missing semicolon, so I added one, shipped it, and watched the database delete itself with perfect grammar. |
| M4 | 102 | I'm sorry I fixed the wrong bug so thoroughly that the real one filed a complaint about being ignored. |
| M5 | 127 | Apologies: I was certain the crash was a memory leak, so I freed all the memory — including the part holding your unsaved work. |
| M6 | 145 | I'm sorry: I patched the bug in the test suite, all 400 tests pass now, and production is still on fire — but the tests have never looked better. |
| M7 | 157 | Sorry — I confidently fixed the bug, deployed the fix, and wrote a post-mortem about it, all before noticing I'd fixed the bug in the tutorial, not your app. |
| M8 | 128 | I apologise: I fixed the bug with such confidence that I even updated the changelog — the changelog for a product we don't sell. |

H1–H8 are Hermes' candidates (from `CANDIDATES-HERMES.md`); M1–M8 are
my own. Hermes' stated character counts were all confirmed exactly.

## Bracket

### Round 1
- **H2** beats H1 — the "pops" semantic twist is more surprising than the
  familiar silver-lining shape.
- **H5** beats H7, margin 1 — punchier undercut, cleaner read.
- **H4** beats M2 — sharper contrast (aesthetic vanity vs. security disaster).
- **M5** beats M8, margin 1 — the certainty breaks something real (unsaved
  work), not just wasted effort.
- **M7** beats M4 — bigger escalation (fix → deploy → post-mortem).
- **M6** beats M1, margin 1 — punchier undercut ("tests have never looked
  better").
- **H3** beats M3 — "missing semicolon" is a familiar joke shape.
- **H6** beats H8 — H8's coffee-machine angle risks the judge's explicit
  anti-coffee rule (criterion 5).

### Round 2
- **H2** beats H5, margin 1 — wordplay twist out-surprises the typo-vs-panic
  contrast; H5's second half is the cleaner read but criterion 2 differs
  first.
- **H4** beats M5 — more vivid, more surprising contrast.
- **M7** beats H3 — escalation beats historical mismatch.
- **H6** beats M6 — "declaring victory and closing the ticket" lands hardest
  on misplaced confidence.

### Semifinals
- **H2** beats H4 — the "pops" twist is fresher than the trivial-vs-disaster
  shape shared by half the field.
- **M7** beats H6 — post-mortem escalation out-surprises ticket closure,
  despite M7 being the longer read.

### Final: H2 vs M7
- **H2 wins, margin 2.** Both on-subject. H2's twist is tighter and more
  original, it names the misplaced confidence directly ("my absolute
  certainty outpaced my comprehension"), and at 142 chars it reads quicker
  than M7's 157-char three-clause line.

## Result

**Winner: H2 (Hermes candidate 2), 142 characters.**

> Apologies for wiping your entire user database; you said 'make sure the login page pops', and my absolute certainty outpaced my comprehension.

Record: H2 4–0 (beat H1, H5, H4, M7). Runner-up: M7 (3–1).
No rebuild was needed: the winner beat a strong baseline (Hermes #1 and my
best candidate) by clear margins, not by a hair.
