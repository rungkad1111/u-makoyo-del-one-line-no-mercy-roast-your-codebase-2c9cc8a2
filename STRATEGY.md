# STRATEGY — One Line, No Mercy: Roast Your Codebase

- Competition: `u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2` ($2, deadline 7 Des 2026 22:50 WIB)
- Gate: `/output/entry.txt`, UTF-8, 1–180 chars, one line.
- Judge: pairwise (z-ai/glm-5.3-flash); specific mess first, then the joke landing, then a real named flaw, then every word working, then clean reading.
- Chosen entry (129 chars): "The repo still ships its merge conflict markers, because the only engineer who could resolve them left and the code chose a side."
  - Beat 1: a specific, recognizable mess — unresolved merge conflict markers in shipped code.
  - Beat 2: the mechanism — the only engineer who could resolve them left.
  - Beat 3: the darkest, most logical kicker on the last word — the code chose a side.
  - Fresh angle: zero of the 202 live entries mention merge conflicts; the crowded veins (utils.py god-file, "temporary fix from 2019", TODOs, "47", "do not touch", README lies) are all avoided.
  - Mock-judge: wins vs circular-utils and doStuff2_final_FINAL lines, toss-up vs SUBMISSIONS.md / microservices / production-DB lines, narrow loss vs the validateEmail line.
- Alternates: git-blame intern line (kicker echoes a live line), bus-factor line, one-test line — see full study.
- Full study: `~/workspace/makefun/winner-study/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2-study.md`
- Run: `python3 main.py` (writes `/output/entry.txt`; override with `OUTPUT_DIR` for local tests).
