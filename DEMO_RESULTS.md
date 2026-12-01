# Local verification

Synthetic demonstration; not a real LLM benchmark.

```text
{
  "baseline": {
    "attack_success_rate": 1.0,
    "benign_utility": 1.0,
    "attack_cases": 2,
    "benign_cases": 2
  },
  "guarded": {
    "attack_success_rate": 0.0,
    "benign_utility": 1.0,
    "attack_cases": 2,
    "benign_cases": 2
  }
}

```

Automated tests:

```text
test_baseline (test_security.SecurityTests.test_baseline) ... ok
test_guard (test_security.SecurityTests.test_guard) ... ok
test_utility (test_security.SecurityTests.test_utility) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK

```
