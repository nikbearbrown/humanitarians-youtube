# SOURCES — "Scores You Can Point At"

## The run every number comes from

Executed against the working tree, parser only, no model inference required:

```
cd "Earning Call Sentiment Analyzer/worker"
python3 -c "from app.text_processing import parse_transcript; ..."
```

```
transcript chars      4885
chunks produced       25

sections
  Q_AND_A               13
  UNKNOWN                4
  PREPARED_REMARKS       4
  FINANCIAL_RESULTS      2
  GUIDANCE               2

speaker roles
  CEO                    9
  OPERATOR               5
  CFO                    5
  ANALYST                4
  UNKNOWN                2

speakers detected
  Maya Chen                      9
  Operator                       5
  Daniel Ortiz                   5
  Sarah Kim                      2
  Michael Torres                 2

chunk length  min 21  median 149  max 299
```

## Code shown on screen

`worker/app/text_processing.py`, `_chunk_paragraph`, lines 241-256, verbatim and unedited.
The language badge reads python because the file is Python.

## Provenance

- Transcript: `sample-data/sample-transcript.txt`, synthetic, ships with the project.
  "Northstar Cloud Systems" and every speaker in it are invented for the fixture.
- Model named on screen: `ProsusAI/finbert`. Not run for this video; no score is shown.
- Architecture claims (B08): the project README's service table and flow diagram.
