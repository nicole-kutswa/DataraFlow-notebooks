"""Simple DSA practice checker.

Usage:
    from dsa_practice import Practice

    p = Practice()
    p.dsa("d01", tags_balanced, TESTS_D01, compare="exact")
"""

class Practice:
    """Run test cases against a DSA solution."""

    def dsa(self, problem_id, fn, tests, compare="exact"):
        """
        Test a function against expected outputs.

        Each test should be:
            (input, expected_output)          for one function argument
            ((arg1, arg2), expected_output)   for multiple arguments

        compare:
            "exact" - compare actual and expected using ==
        """
        if compare != "exact":
            raise ValueError(
                f"Unsupported comparison mode: {compare!r}. "
                "Currently, use compare='exact'."
            )

        all_passed = True

        print(f"Running {problem_id} tests for {fn.__name__}...")
        print("-" * 45)

        for number, (inputs, expected) in enumerate(tests, start=1):
            try:
                if isinstance(inputs, tuple):
                    actual = fn(*inputs)
                else:
                    actual = fn(inputs)

                passed = actual == expected

                if passed:
                    print(f"Test {number}: PASSED")
                else:
                    all_passed = False
                    print(f"Test {number}: FAILED")
                    print(f"  Input:    {inputs!r}")
                    print(f"  Expected: {expected!r}")
                    print(f"  Got:      {actual!r}")

            except Exception as error:
                all_passed = False
                print(
                    f"Test {number}: ERROR - "
                    f"{type(error).__name__}: {error}"
                )

        print("-" * 45)
        result = "ALL TESTS PASSED" if all_passed else "SOME TESTS FAILED"
        print(f"{problem_id} | {fn.__name__}: {result}")

        return all_passed


# Create the checker object used in notebook calls like p.dsa(...)
p = Practice()
