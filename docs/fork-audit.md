# Fork audit · 2026-12-26 UTC

For [axisrow #7](https://github.com/axisrow/notebooklm-skill/issues/7), start with **sebastiancontz** for small, independently testable ideas. No fork warrants wholesale adoption. Two authors explicitly offer maintained forks, but neither shows repeated development dates on the default branch. For [#1](https://github.com/axisrow/notebooklm-skill/issues/1), the situation has changed since filing: [upstream archived the project](https://github.com/PleasePrompto/notebooklm-skill/commit/c80722d3f27d65e06b6579add201bf69b99101d0) on September 10. [All 34 upstream PRs](https://github.com/PleasePrompto/notebooklm-skill/pulls?q=is%3Apr+is%3Aclosed) are closed. Only [PR 1](https://github.com/PleasePrompto/notebooklm-skill/pull/1) merged.

## What to investigate after #2–5

1. **Constrain runner entry points.** [Our runner](https://github.com/axisrow/notebooklm-skill/blob/eea5cb28ba79ab8b078a1eaa44ce9ec44f75dbf8/scripts/run.py) joins the supplied script name to the scripts directory and checks existence. [sebastiancontz's runner](https://github.com/sebastiancontz/notebooklm-skill/blob/f897b3c2e1c42fd671fbef1c36f71401afa76f96/scripts/run.py) restricts names and checks resolved paths. Reimplement only the path policy, preserving supported aliases. Test with temporary dummy files including an out-of-directory symlink. Invalid choices must stop before setup.
2. **Prevent simultaneous use of one profile.** [Our browser launcher](https://github.com/axisrow/notebooklm-skill/blob/eea5cb28ba79ab8b078a1eaa44ce9ec44f75dbf8/scripts/browser_utils.py) shares a persistent profile. Compare [profile locking](https://github.com/sebastiancontz/notebooklm-skill/blob/f897b3c2e1c42fd671fbef1c36f71401afa76f96/scripts/browser_utils.py) with [ahzmr's queue](https://github.com/ahzmr/notebooklm-skill/blob/0f192cd96d3e83536277219eabc1f5ddc2dbbbf4/scripts/concurrency.py). Prefer one bounded lock per profile. Test two processes on a temporary directory, including release on error. Keep CDP, cookie handling and deletion of browser locks out of scope. [PR 19](https://github.com/PleasePrompto/notebooklm-skill/pull/19) also touches browser lock files.
3. **Separate answer text from the Thoughts panel.** [Our polling loop](https://github.com/axisrow/notebooklm-skill/blob/eea5cb28ba79ab8b078a1eaa44ce9ec44f75dbf8/scripts/ask_question.py#L135-L151) accepts stable text from the last element. [tatecarson](https://github.com/tatecarson/notebooklm-skill/blob/92ebc62593474d1c3ac0614500eb5897c15ab779/scripts/ask_question.py) excludes a nested thinking panel. Add synthetic DOM cases for a panel alone, a panel plus prose, and an older answer. Coordinate with #4 and the stale-answer work in upstream [28](https://github.com/PleasePrompto/notebooklm-skill/pull/28) and [47](https://github.com/PleasePrompto/notebooklm-skill/pull/47). Keep domain handling separate.
4. **Defer batch limits until needed.** [Offline UTF-8 sizing](https://github.com/sebastiancontz/notebooklm-skill/blob/f897b3c2e1c42fd671fbef1c36f71401afa76f96/scripts/question_length.py) and [its tests](https://github.com/sebastiancontz/notebooklm-skill/blob/f897b3c2e1c42fd671fbef1c36f71401afa76f96/tests/test_question_length.py) suggest checking every item before submitting any. Treat the budget as local policy. No service limit was verified.

## Successor evidence

- [sebastiancontz](https://github.com/sebastiancontz/notebooklm-skill/tree/f897b3c2e1c42fd671fbef1c36f71401afa76f96/tests) has six test modules and 24 additional commits from July 3 to December 13. It is the only observed additional tip dated November 26 or later. Its 29-file delta includes auth, install and execution paths.
- [pbellob](https://github.com/pbellob/notebooklm-skill/blob/790ee67cc30ddd46f0b027f01d38930289d10005/README.md) claims maintenance and adds sync and debug scripts (three commits on October 21). [blandersen](https://github.com/blandersen/notebooklm-skill/blob/44b4249febc0398f16e026bd81e91cf9470cdd84/README.md) makes the same claim (one October 16 commit across 18 files, including dependencies). Both overlap historical domain and capture PRs. Sustained maintenance remains unproven.
- [cclank](https://github.com/cclank/notebooklm-skill/blob/06af166c296ffc8d3ff93aa5d354f024380e024a/scripts/upload_sources.py) had 140 stars and 16 children. Its upload work overlaps [43](https://github.com/PleasePrompto/notebooklm-skill/pull/43). Sixteen repositories share this exact tip dated December 26, 2025. Count it once.

## Coverage and verification

[Inventory](fork-inventory.csv) from [fork listings](https://api.github.com/repos/PleasePrompto/notebooklm-skill/forks?per_page=100&page=1), ten pages of up to 100, followed recursively for nonzero child counts and deduplicated by repository ID. The issue's historical 871 cannot be reconstructed from current listings. The repository counter read 917, while listings returned 933 distinct IDs. Sixteen comparisons and corresponding repository lookups returned HTTP 404. Their contents remain unknown.

| Default branches | Identical | Behind only | Ahead only | Diverged | 404 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 910 direct | 69 | 759 | 6 | 60 | 16 |
| 23 nested | 0 | 4 | 0 | 19 | 0 |

Compare upstream master at the archive commit above with each owner and default branch using GitHub REST `compare/{archive_sha}...{owner}:{branch}`. For replay use the inventory's immutable head SHA instead of the moving branch. For zero-ahead results the merge base is the head. Dates are tip committer dates, a proxy for activity. Other branches are outside scope, including axisrow's own upstream PR 51 branch.

Of 85 forks with additional commits, 67 distinct tips remain after grouping by SHA and 65 have a file delta. The topic column summarizes each tip. Numbers in topics identify related historical upstream PRs by subject. The pr_heads column records exact upstream PR head SHAs found among additional commits, shown by PR number. Nine rows match. Squashes and independent rewrites can escape this check. A targeted search of added lines in the 34 PR file lists (149 entries) found no exact resolve_script_name, thinking-chain-view or QUESTION_MAX_BYTES markers. This cannot rule out equivalent implementations.

Signals are text search hints across added lines including docs (URLs and network calls, session references, execution primitives, long encoded-looking strings), install paths and workflows. Missing patch means GitHub omitted at least one patch. Empty signals give no safety assurance. This is triage from metadata, file lists and selected patch text. No fork was checked out or executed. Follow [#6](https://github.com/axisrow/notebooklm-skill/issues/6) for each future change, including full review for suspicious Unicode, unrelated edits and state handling. Credit authors in CHANGELOG when reimplementing. Exclude captured output, history deletion, publishing workflows and vendored installers from adoption.

Run from the repository root with Python 3 to check the snapshot offline.

```python
import csv
from collections import Counter

with open("docs/fork-inventory.csv", encoding="utf-8") as source:
    rows = list(csv.DictReader(source))
assert len(rows) == len({r["id"] for r in rows}) == 933
assert Counter(r["status"] for r in rows) == {
    "identical": 69, "behind": 763, "ahead": 6, "diverged": 79, "404": 16
}
active = [r for r in rows if int(r["ahead"] or 0)]
assert len(active) == 85 and all(r["topic"] for r in active)
assert len({r["head"] for r in active}) == 67
assert len({r["head"] for r in active if int(r["files"])}) == 65
assert sum(bool(r["pr_heads"]) for r in active) == 9
```
