# Test results

Run on 25 December 2026 with Playwright and headless Chromium 159. Sample steps were clicked, not every control.

| Test (Chromium 159, headless) | Expected | Actual | Evidence |
|---|---|---|---|
| Load and click sample steps in all 7 pages at 1366×850 (Man in the Middle: load only) | No script errors | Passed after the Credential Stuffing fix | [smoke test](../scripts/smoke_test.py) |
| Requests to other hosts during those runs | None | None seen | [smoke test](../scripts/smoke_test.py) |
| Page width at 390 px, all 7 pages | No sideways scroll | 0 px overflow after the fix (4 pages overflowed before) | [smoke test](../scripts/smoke_test.py) |
