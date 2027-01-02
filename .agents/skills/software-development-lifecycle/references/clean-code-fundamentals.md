# Clean code fundamentals

A reviewer should be able to tell what the code promises, how it can fail and which test would catch a broken promise. Start from one example. Use the [software development skill](../SKILL.md) for the surrounding build, debugging and release workflow.

## Make the next change easier to check

| Habit | A useful review question | Practical action |
| --- | --- | --- |
| Name the domain and units | Could a caller confuse cents with dollars or a subtotal with the final total? | Use `subtotal_cents` and `standard_shipping_cents`. Follow the repository’s naming and formatting conventions. |
| Give each function one responsibility | Can you state its job without describing unrelated work? | Separate the shipping decision from loading an order, formatting a reply and sending it. |
| Make the contract explicit | What does zero, absence or invalid input mean? | Declare accepted types, units, return value and failure behavior. Preserve legitimate zero values. |
| Keep control flow simple | Can the reader see the normal case and the exceptions? | Reject invalid input early. Name complex conditions. Avoid deep nesting and unexpected state changes. |
| Keep it simple (KISS) | Does an extra layer make a present decision clearer? | Prefer a direct calculation when the policy has two outcomes. |
| Avoid repeating knowledge (DRY) | Must two pieces of code change for the same reason? | Give each policy one implementation. Similar-looking rules for separate products may need to evolve independently. |
| Build what is needed (YAGNI) | Which current requirement needs this extension point? | Wait for a real second shipping policy before designing a carrier framework. |
| Make failures visible | Could an error become a convincing but incorrect result? | Return a clear error for invalid input. Never turn a failed lookup into free shipping. |
| Explain decisions | What would surprise the next maintainer? | Document an exception, constraint or policy source. Remove stale comments and avoid narrating obvious syntax. |
| Test behavior | What single mistake would these tests catch? | Check the result at a boundary, on either side of it and for invalid inputs. Keep expected answers independent of the implementation. |

Use complexity and line counts to direct review. A short expression that hides a business rule still needs work. Follow enforced repository limits and avoid splitting a coherent calculation into arbitrary fragments.

## Worked refactor

The [AI workflow exercise](../../automation-and-personal-systems/references/ai-workflow-fundamentals.md) uses a fictional standard shipping policy. Here the caller has already selected standard delivery and supplied the USD subtotal after discounts, before tax. Inputs are plain integers in cents. Invalid types raise `TypeError` and negative values raise `ValueError`. The fee is 499 cents below 5,000 cents and zero from 5,000 cents onward.

**Before.** This implementation works, but the reader has to trace nested branches and infer the meaning of the two numbers. Save the original function for the exercise.

```pycon
>>> def standard_shipping_cents(subtotal_cents: int) -> int:
...     if type(subtotal_cents) is int:
...         if subtotal_cents >= 0:
...             if subtotal_cents < 5000:
...                 return 499
...             return 0
...         raise ValueError("subtotal cannot be negative")
...     raise TypeError("expected whole cents")
>>> original = standard_shipping_cents

```

**After.** Name the policy values, keep the public signature and reject invalid inputs before applying the rule. Use an exact type check here because this exercise excludes booleans and integer subclasses.

```pycon
>>> FREE_SHIPPING_MINIMUM_CENTS = 5_000
>>> STANDARD_FEE_CENTS = 499
>>> def standard_shipping_cents(subtotal_cents: int) -> int:
...     if type(subtotal_cents) is not int:
...         raise TypeError("expected whole cents")
...     if subtotal_cents < 0:
...         raise ValueError("subtotal cannot be negative")
...     if subtotal_cents >= FREE_SHIPPING_MINIMUM_CENTS:
...         return 0
...     return STANDARD_FEE_CENTS

```

**Check both versions.** The expected fees come from the policy. Reusing the production comparison to compute the expected answer would hide a boundary mistake.

```pycon
>>> cases = [0, 4_999, 5_000, 5_001]
>>> for calculate in (original, standard_shipping_cents):
...     print([calculate(amount) for amount in cases])
[499, 499, 0, 0]
[499, 499, 0, 0]
>>> for calculate in (original, standard_shipping_cents):
...     for bad in (-1, True, 50.0, None, "5000"):
...         try:
...             calculate(bad)
...         except (TypeError, ValueError) as error:
...             print(type(error).__name__, error)
...         else:
...             raise AssertionError("accepted an invalid subtotal")
ValueError subtotal cannot be negative
TypeError expected whole cents
TypeError expected whole cents
TypeError expected whole cents
TypeError expected whole cents
ValueError subtotal cannot be negative
TypeError expected whole cents
TypeError expected whole cents
TypeError expected whole cents
TypeError expected whole cents

```

From the project root, review the Python examples above and run them with the standard library.

```sh
python3 -m doctest -v .agents/skills/software-development-lifecycle/references/clean-code-fundamentals.md
```

**Try breaking it in a copy.** Change the final threshold comparison from `>=` to `>`. The $50.00 customer would be charged $4.99. The test should fail at 5,000 cents even though both neighboring amounts still pass. Restore the inclusive comparison and rerun.

## Apply it to a real change

1. Establish the public contract and run the existing tests. For unclear legacy behavior, write a characterization test and ask whether any surprising result should change.
2. Refactor in small steps. Preserve observable results, errors and side effects. Keep a policy change separate from a readability change.
3. For a bug fix, demonstrate the failure on the old behavior and success after the fix. For a pure refactor, the same contract tests should pass before and after.
4. Review the diff. Check names, new dependencies, data exposure, error paths and rollback. Run the applicable formatter, linter, type checker and test suite. Report any checks you could not run.

See [Google’s code review guidance](https://google.github.io/eng-practices/review/reviewer/looking-for.html) for design, naming, complexity and tests, [Martin Fowler’s refactoring definition](https://refactoring.com/) for behavior preservation, and [PEP 8](https://peps.python.org/pep-0008/) for Python conventions. The examples are original exercises.
