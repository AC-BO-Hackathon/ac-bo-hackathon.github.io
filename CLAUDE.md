## Writing style

- NEVER use em dashes (`—`) or en dashes (`–`)
- Do not sound pretentious, and do not sound like AI slop

## Coding Agent

- In your comment replies, you may be tempted to use #<numeral> style text, such as when you're saying "the number 1 best option is ...". If you're referring to an issue or pull request **in the same repository as your session**, leave it as, e.g., "#1", since this auto-formats as an issue or PR link. Otherwise, state "No. 1" or "number 1" so that you don't get a spurious hyperlink to an irrelevant issue or PR.
- Be cautious with `~` ("approximately") since if you use it too many times it starts causing strikeout formatting in markdown previews
- Include plots directly in your comment reply via `![image name](https://github.com/<user/org>/<repo>/blob/<shortened-commit-hash>/<filename>?raw=true)`. Truncate the commit hash to the first 7 characters only. For example, `https://github.com/AccelerationConsortium/evaluation-metrics/blob/52754e7/scripts/bo_benchmarks/demonstrations/branin_campaign_demonstration_results.png?raw=true`. For provenance, ensure you use the shortened (7-character) commit hash, not the branch name
- If you mention files in your comment reply, add direct hyperlinks based on the shortened (7-character) commit hash
- IMPORTANT: Never echo/grep/print environment secrets. These should never be exposed in your terminal history or other outputs

### Opening a new PR from a run started on a PR

The action's push wrapper (`git-push.sh`) only updates the branch the run
started on, so on an open PR it can't create a branch for separate work. When
the request calls for a new PR (a spin-off, a stacked PR, work that doesn't
belong in this PR's diff), the repository's owner authorizes this, and it is not a
workaround of the action:

1. Commit the work on a local branch (base it on `main`, or on this PR's branch
   for a stacked PR).
2. `bash <(git show origin/main:scripts/push_new_branch.sh) claude/<slug>`.
   This runs main's copy, which older PR branches don't have and a PR can't
   change. It only creates new `claude/*` branches: it refuses any other name
   and any branch that already exists, and never overwrites.
3. `gh pr create --head claude/<slug> --base <main or this PR's branch>`, and
   link the new PR in your comment.

Everything else keeps the wrapper's rule: never push to `main`, to a person's
branch or to another existing PR's branch, and never force-push. Use the
wrapper for pushes to this run's own branch as usual.

### The GitHub token dies at minute 60 (push early, re-mint to continue)

The GitHub App token a session starts with (`GITHUB_TOKEN`/`GH_TOKEN` in the
session environment, and embedded in the origin remote URL) expires exactly 60
minutes after the Run Claude Code step starts. The session keeps running, but
`git push` fails, `gh` fails, and the MCP tool that updates the progress
comment fails, all with 401, so from the outside the session goes silent while
finished work stops landing.

- Push and update the tracking comment early and often. Treat minute 50 as the
  deadline for anything that must reach GitHub, in case recovery fails.
- At the first 401 from a push or `gh` call (or proactively around minute 55),
  run `python scripts/refresh_github_app_token.py`. It re-runs the action's
  own OIDC exchange, saves a fresh one-hour token to `/tmp/.ghtok` (mode
  0600), and re-points the origin remote at it, so plain `git push` works
  again. Validated live on a 125 minute session that re-minted hourly.
- `gh` keeps reading the dead token from the environment, so prefix each call:
  `GH_TOKEN=$(cat /tmp/.ghtok) gh ...`. Separately, `DEFAULT_WORKFLOW_TOKEN`
  is a distinct token that lasts the whole job and works for reads at any age.
- The MCP comment tool cannot be re-keyed mid-session. After a re-mint, update
  the tracking comment over REST instead: write the body to a file and run
  `GH_TOKEN=$(cat /tmp/.ghtok) gh api -X PATCH
  repos/$GITHUB_REPOSITORY/issues/comments/<comment-id> -F body=@that-file`.
- A re-minted token also lives one hour, so re-run the script each hour it is
  needed. Never echo, log, or commit a token value; the script prints only
  statuses and lengths.

## Edison Scientific

When waiting on an Edison task in GitHub Actions, NEVER run the polling script in the background (run_in_background, nohup, &, or the Monitor tool) — the runner is destroyed the moment you post your final comment, killing background processes; Monitor counts as background and dies the same way. Also be aware that the agent harness BLOCKS the shell `sleep` builtin in foreground Bash calls (the error message suggests Monitor — do NOT follow that suggestion, it recreates the background-death failure; this killed several past sessions). The pattern that works: put the wait INSIDE a single blocking Python call — Python-side `time.sleep` is not blocked — and run it as ONE foreground Bash call with an explicit long timeout (max 3600000 ms). Run exactly this (adjust only the task-id path):

```bash
# ONE foreground Bash tool call with timeout: 3600000
python - <<'EOF'
import json, os, time
from edison_client import EdisonClient

client = EdisonClient(api_key=os.environ["EDISON_PLATFORM_API_KEY"])
task_id = json.load(open("outputs/<...>/_task_id.json"))["task_id"]
while True:
    task = client.get_task(task_id=task_id, verbose=True)
    status = str(task.status)
    print("status:", status, flush=True)
    if status in {"success", "fail", "failed", "cancelled", "error"}:
        break
    time.sleep(240)
EOF
```

Equivalently, run a repo script whose own `while ... time.sleep(...)` loop does the waiting (e.g. `python scripts/explore_case_studies.py stage8-wait`) as a single long-timeout Bash call. Do not post your final comment until results are fetched and committed, or ~45 minutes of wall-clock have elapsed — in which case commit the task-id file and state that a follow-up @claude comment is needed to fetch. If you need to upload files, use analysis query type. See the docs: https://edisonscientific.gitbook.io/edison-cookbook/edison-client. Here is the endpoint you should use: https://api.platform.edisonscientific.com. The API key is `EDISON_PLATFORM_API_KEY`. Don't expose this secret, e.g., by echoing or grepping it. Pass the API key in explicitly:

```
from edison_client import EdisonClient, JobNames
client = EdisonClient(api_key=EDISON_PLATFORM_API_KEY)
```

Whenever you retrieve results (either during the current agent session or during the next session), make sure to fetch and commit all artifacts associated with a trajectory.

If using Edison Analysis, refer to https://docs.edisonscientific.com/edison-client/file-management#upload for instructions on how to upload files. If able to use Context7, to better inform use of EdisonClient, see https://context7.com/future-house/edison-client-docs/llms.txt?tokens=10000

## LaTeX

Install MiKTeX instead of TeXLive to reduce download size and time. In the first installation of MiKTeX, download known required packages based on the LaTeX file itself, and install anything else ad-hoc as needed.

`main.tex` needs `revtex4-2`, `pdfx` (PDF/A-1b), `fontawesome5`, `siunitx`, `mhchem`, `tcolorbox`, `glossaries`, and `longtable`. It **requires shell-escape**: Table 1 and the per-project summaries are pulled in with `\input{|python3 python_scripts/...}`, so compile with `-shell-escape`.

Compile with `latexmk -pdf -f -shell-escape -interaction=nonstopmode main.tex`. The `-f` is **not optional**: several Zotero-exported entries in `references.bib` carry `language = {en}`, which `apsrev4-2.bst` renders as `\selectlanguage{en}` in the `.bbl`, and babel only knows `english`. The error is recoverable and the bibliography typesets correctly, but without `-f` latexmk stops on the non-zero return code before the passes that resolve citation numbers, and every citation comes out blank.

## Manuscript revision (Digital Discovery)

- Reviewer replies live in `RESPONSE_TO_REVIEWERS.md`, addressed to the referees (not to the maintainer), quoting their text with `>` and interspersing responses. Replies are terse (roughly 100 characters): no "thank you", no "Agreed", no dashes or arrows; write "Fixed"/"Addressed"/"Added as" plus a manuscript section pointer, and "Noted." where the referee only flagged circumstances. Referee quotes stay verbatim, including their own dashes.
- The latexdiff baseline is recorded in `latex/SUBMITTED_BASELINE.txt`; regenerate the marked-up PDF with `scripts/make_latexdiff.sh`. That script flattens the `\input{|python3 ...}` pipes in both trees first — latexdiff cannot see through them, and without flattening the diff silently reports no change to the project listing.
- Figures 2, 4, and 5 are **generated**, not hand-edited: `scripts/fix_manuscript_figures.py` derives `world_map_readable.png`, `gathertown_redacted.png`, and `posters_redacted.png` from the committed originals (a white stroke around the map-inset labels, and participant-name redaction). Re-run the script rather than editing the PNGs, and keep the originals in place as its inputs.
- The per-project summaries rendered into the manuscript come from `_projects/json_summaries/`, **not** `project_video_summaries/`. The latter is the raw pipeline output and carries `"status": "failed"` records for the six projects with no video submission (14, 19, 23, 29, 34, 42); those six were missing from the submitted manuscript because nothing was ever copied across for them.
- `RESPONSE_TO_REVIEWERS.pdf` is built by `scripts/make_response_letter.sh` (pandoc + pdflatex), not hand-rendered. `latex/response_letter_style.tex` makes the PDF look like a markdown preview: referee blockquotes in muted gray behind a light gray left bar, underlined referee headings. Headings and their underlines are boxed together and given `\needspace` so page breaks cannot orphan either one; keep those guards if editing the style.
