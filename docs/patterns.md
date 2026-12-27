---
icon: lucide/regex
---

# Patterns

`REPORT_REGEX` is the public format string for a report citation. Compile it
with `re.I | re.X`; `REPORT_PATTERN` is the package's already-compiled version
for ordinary matching.

```python
import re

from citation_report import REPORT_REGEX

pattern = re.compile(REPORT_REGEX, re.I | re.X)
```

## Citation Shape

Every report citation has a required volume, publisher, and first page.

| Component | Capture group | Accepted form |
| --- | --- | --- |
| Volume | `volume` | An ASCII numeric volume, with the documented `-A` or `a` suffix where observed |
| Publisher | `publisher` | A recognized `Phil.`, `SCRA`, `O.G.`, or `CA Rep. [2d]` form |
| Page | `page` | The first page, optionally with the observed `a` or `-A` suffix |
| Citation | `volpubpage` | The complete required three-part citation |
| Date | `report_date` | An optional report date supplied by `citation-date` |

For example, `42 SCRA 109, 117-118, October 29, 1971` captures `42 SCRA 109`
as `volpubpage`. A single numeric pinpoint or range and a date are independent
optional suffixes; pinpoints are not part of report identity.

## Publisher Variants

The grammar accepts common source spellings including `Phil. Reports`, `S.C.R.A.`,
`Off. Gaz.`, and `Off. Gazette` where their punctuation follows the observed
forms.

In `12 CA Rep. [2d] 670`, the publisher is `CA Rep. [2d]`. Both the period
after `Rep` and the bracketed `[2d]` are required.

Attached superscript and circled footnote markers are accepted as page
boundaries but are never folded into the page number. Other OCR or Unicode
spelling variants are intentionally unsupported until they have a regression
fixture.

Use the documented named groups when embedding this pattern in a larger regex.
The internal groups (`PHIL_PUB`, `SCRA_PUB`, `OG_PUB`, and `CA_PUB`)
support label normalization and should not be used as a downstream API.

## Compose Safely

`REPORT_REGEX` contains named groups and should appear only once in a composed
regular expression. Use `REPORT_PATTERN` directly when no additional grammar
is needed.

```python
from citation_report import REPORT_PATTERN

match = REPORT_PATTERN.search("1 Phil. Reports 100")
assert match is not None
assert match.group("volpubpage") == "1 Phil. Reports 100"
assert match.group("publisher") == "Phil. Reports"
```
