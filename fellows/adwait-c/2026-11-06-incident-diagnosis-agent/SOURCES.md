# SOURCES — "An Agent That Cannot Have a Hunch"

## Runs

```
cd ai-incident-diagnosis-agent
python3 -m pytest tests/ -q
```
```
....................                                                     [100%]
20 passed in 0.03s
```

Scenario and runbook enumeration, read directly from the package:

```
scenarios defined: 6
  oom_killed        -> oom-killed.md
  crashloop_config  -> crashloopbackoff.md
  cpu_throttling    -> cpu-throttling.md
  image_pull        -> image-pull.md
  high_error_rate   -> high-error-rate.md
  disk_pressure     -> disk-pressure.md

runbooks on disk: 6
  cpu-throttling.md  crashloopbackoff.md  disk-pressure.md
  high-error-rate.md  image-pull.md  oom-killed.md
```

## Code shown on screen

`benchmark/benchmark.py`, the scoring block ending `return (signal_ok and runbook_ok), notes`,
verbatim. Badge reads python because the file is Python.

## Quoted on screen

`benchmark/benchmark.py` module docstring, the "What this measures HONESTLY" and "What this
does NOT measure" sections, condensed but not altered in meaning.

## Not run

`benchmark/benchmark.py` itself requires an API key and was not executed for this video. No
benchmark figure appears on screen.
