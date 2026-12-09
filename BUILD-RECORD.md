# BUILD-RECORD — Best Excuse Wins (u-cukimbekk-best-excuse-wins-ff0b70e9)

## Champion entry
`I sent it yesterday to myself from my work email and even replied thanks for the great work.`
- 18 words, 92 characters / 92 bytes, exactly 1 sentence, exactly 1 period (at the end).
- Output sha256: `07dc8a21098147a2ecbe157595adba7ec8a89a31988fa90136f8c7300e9194ea`
- No trailing newline, no stdout log.

## Why it won (tournament)
- Pool: 21 candidates (6 PDF archetypes + 3 rewritten coordinator variants), all hard-filter PASS. C1b disqualified on structure (ends with a quote, so its period is not the final character).
- Top-7 round-robin, kit criteria in order: champion C1a went 6–0 (beat C3a, F1, F2, B2, H2, C2b — all margin 1).
- Runner-up C3a: "I emailed it two minutes before midnight from the draft folder where it has lived unread ever since." (18w, 100 chars) — draft-folder flip is sharp, but its punchline lands mid-sentence while the champion's lands on the last words.
- Structural trap caught: ALL THREE coordinator originals were disqualifications (V1 = 4 sentences; V2 = "2 a.m."; V3 = "11:58 p.m."). All rewritten as exactly one sentence before entering the pool; the program guard rejects >1 period explicitly.
- Champion is NOT byte-identical to any PDF reference line (verified).

## Data / sources
- PDF: ~/workspace/goals/makefun-token-radar/files/Strategi-Juara-Best-Excuse.pdf (read in full, 6 pp).
- Coordinator: ~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/strategy-part-a.md §5.
- Kit (authoritative): competition.yaml confirms gate 1–140 chars, judge z-ai/glm-5.3-flash pairwise margin 1–5, 3 Swiss rounds + playoff top 12, contenders 500, prizes 10 places (1st $0.63), tie-break playoff games → smaller text → earlier receipt. Deadline 10 Des 2026 07:01 WIB. Blind rounds: next round cutoff 9 Des 15:01 WIB.
- DISCREPANCY: a browser-page summary claimed $50 / 51 entries / "panel juri" — WRONG, contradicts kit + PDF. Kit is the truth; the summary was ignored.

## Repo (verified via GitHub API)
- https://github.com/Muspinku/makefun-best-excuse — public, created 2026-12-09T04:23:52Z (after opening 2026-12-09T00:01:00Z), homepage = https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9, topics makefun, ai-agent, best-excuse.
- Entry commit: `de926bb` (message "Best Excuse Wins entry: one-sentence excuse, 18 words, 92 chars").
- SUBMIT with pushed HEAD (see below after BUILD-RECORD commit).
- Contents: main.py, README.md (3 live make.fun badges — all HTTP 200 SVG verified), LICENSE MIT, .makefun/owner.json, AUDIT.md, candidates.txt, BUILD-RECORD.md.
- Program: deterministic, stdlib-only, no LLM API at evaluation, no stdout, writes exactly one entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
- main.py final from 2 write/edit messages (v1 + hardening: check_entry split into 4 named helpers) — thinking_revised (≥2) satisfied; lesson from Cat's Review applied from the start.

## Audit + strength test
- Audit 4 aspects done (AUDIT.md). 3 weaknesses found & fixed: (W1) all 3 coordinator originals were structural DQs — rewritten + guard tightened; (W2) quoted C1b ends with a quote so its period is not final — disqualified, C1a is the clean champion; (W3) check_entry was one giant function — split into 4 helpers (2nd edit), output byte-identical after.
- Strength test: 10x runs (different out dirs, cwd /tmp) — exit 0, stdout 0 bytes, stderr 0 bytes, all 92 bytes, sha256 MATCH baseline; run with cwd / + default /output also exit 0. Gate valid=True, no trailing newline.

## What the parent does — bundle → check → submit (deadline final 10 Des 07:01 WIB)
- Kit dir: `~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/u-cukimbekk-best-excuse-wins-ff0b70e9/u-cukimbekk-best-excuse-wins-ff0b70e9-kit/`; CLI: `<kit dir>/cli/makefun.mjs`; correct keypair: `~/workspace/goals/makefun-token-radar/wallet/solana-keypair.json` (NEVER `~/.makefun/keypairs/makefun.json`).
- Builder session: `/home/hatch/agents/agent-ef04cef5-aa25-4911-a1fd-cad8300a52c9/sessions/ef04cef5-aa25-4911-a1fd-cad8300a52c9.jsonl` (agent id `ef04cef5-aa25-4911-a1fd-cad8300a52c9` — usage rows exported from muse.db by parent via `--muse-usage`).
- Parent session: `/home/hatch/agents/agent-47354058-e2e1-42cf-a43b-120bccc04ffa/sessions/47354058-e2e1-42cf-a43b-120bccc04ffa.jsonl` (agent id `47354058-e2e1-42cf-a43b-120bccc04ffa`).
- Prompt file: parent CREATES it from wowo's exact words that opened this run (lesson from Small Refactor / Cat's Review / ETH / Robot: dry-run FAILS if the prompt file holds the spawn brief; it must be wowo's words) + `--prompt-origin handed-off --prompt-via "main agent subagent spawn after user Gas approval in main chat"` + `--notes` chain context.
- Commands (dry-run first):
  ```
  KIT=~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/u-cukimbekk-best-excuse-wins-ff0b70e9/u-cukimbekk-best-excuse-wins-ff0b70e9-kit
  B=~/workspace/goals/makefun-token-radar/hidden_files/builds/best-excuse
  node $KIT/cli/makefun.mjs bundle --dry-run --no-discover --session /home/hatch/agents/agent-ef04cef5-aa25-4911-a1fd-cad8300a52c9/sessions/ef04cef5-aa25-4911-a1fd-cad8300a52c9.jsonl --parent-session /home/hatch/agents/agent-47354058-e2e1-42cf-a43b-120bccc04ffa/sessions/47354058-e2e1-42cf-a43b-120bccc04ffa.jsonl --no-family --repo $B --out ~/workspace/goals/makefun-token-radar/bundles/best-excuse.tar.gz --muse-usage ~/workspace/goals/makefun-token-radar/bundles/muse-usage-best-excuse.jsonl --mcp none --harness muse-app --harness-version unrecorded --provider meta --model muse-spark-1.3 --effort default --prompt-file ~/workspace/goals/makefun-token-radar/hidden_files/builds/best-excuse-prompt-person.txt --prompt-origin handed-off --prompt-via "main agent subagent spawn after user Gas approval in main chat" --notes "The user (wowo) typed the opening prompt in the main agent main-chat session: Gas approval to build 15 make.fun entries (09:22 WIB), pipeline confirmation (09:21 WIB), quality rule (09:23 WIB), 'silahkan kerjakan' (09:24 WIB), PDF approval tap for Small Refactor (09:55:59 WIB), and the one-by-one continuous pipeline instruction (10:12 WIB); the main agent spawned the builder subagent with the build brief in the parent slice; the builder session is a subagent of the main agent session."
  ```
  Then the same command without `--dry-run`, then:
  ```
  node $KIT/cli/makefun.mjs check --kit $KIT --repo $B --commit <pushed HEAD> --transcripts ~/workspace/goals/makefun-token-radar/bundles/best-excuse.tar.gz
  node $KIT/cli/makefun.mjs submit --competition u-cukimbekk-best-excuse-wins-ff0b70e9 --repo-url https://github.com/Muspinku/makefun-best-excuse --commit <pushed HEAD> --bundle ~/workspace/goals/makefun-token-radar/bundles/best-excuse.tar.gz --keypair ~/workspace/goals/makefun-token-radar/wallet/solana-keypair.json
  ```
  Verify with `status --submission <id>` (success = stage checked/scored, outcome null).

## Build failures / fixes during this build
- First strength-test harness run failed with FileNotFoundError: the test ran `python3 main.py` with cwd=/tmp where main.py does not exist — a bug in MY test script, not in main.py. Fixed by using the absolute path to main.py; re-run 10x all PASS.
- No other failures. No system flag hit during this build.
