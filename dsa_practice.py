"""DSA practice checker with automatic score tracking.

Usage:
    from dsa_practice import p

    p.dsa("d01", tags_balanced, TESTS_D01, compare="exact")
    p.score()
"""

class Practice:
    """Run DSA test cases and keep track of problem scores."""

    def __init__(self):
        # One entry per problem ID. Re-running a problem updates its score.
        self.scores = {}

    def dsa(self, problem_id, fn, tests, compare="exact", points=1):
        """
        Test a function and record its score.

        Test formats:
            (input, expected_output)         for one function argument
            ((arg1, arg2), expected_output)  for multiple arguments

        By default, a problem is worth 1 point. Full points are awarded
        only when every test passes. Set points=2, points=3, etc. to change
        the value of an individual problem.
        """
        if compare != "exact":
            raise ValueError(
                f"Unsupported comparison mode: {compare!r}. "
                "Currently, use compare='exact'."
            )

        if points < 0:
            raise ValueError("points must be zero or greater.")

        total_tests = len(tests)
        passed_tests = 0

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
                    passed_tests += 1
                    print(f"Test {number}: PASSED")
                else:
                    print(f"Test {number}: FAILED")
                    print(f"  Input:    {inputs!r}")
                    print(f"  Expected: {expected!r}")
                    print(f"  Got:      {actual!r}")

            except Exception as error:
                print(
                    f"Test {number}: ERROR - "
                    f"{type(error).__name__}: {error}"
                )

        all_passed = passed_tests == total_tests
        earned = points if all_passed else 0

        # Store by problem ID so repeated runs don't inflate the score.
        self.scores[problem_id] = {
            "function": fn.__name__,
            "passed": passed_tests,
            "total": total_tests,
            "earned": earned,
            "possible": points,
            "all_passed": all_passed,
        }

        print("-" * 45)
        result = "ALL TESTS PASSED" if all_passed else "SOME TESTS FAILED"
        print(f"{problem_id} | {fn.__name__}: {result}")
        print(f"Problem score: {earned:g}/{points:g} points")

        return all_passed

    def score(self):
        """Display and return the total score for all attempted problems."""
        if not self.scores:
            print("No DSA problems have been tested yet.")
            return 0

        earned = sum(item["earned"] for item in self.scores.values())
        possible = sum(item["possible"] for item in self.scores.values())

        print("\nDSA PRACTICE SCORE")
        print("=" * 45)

        for problem_id, item in self.scores.items():
            status = "PASSED" if item["all_passed"] else "NOT PASSED"
            print(
                f"{problem_id} ({item['function']}): "
                f"{item['earned']:g}/{item['possible']:g} "
                f"| {item['passed']}/{item['total']} tests | {status}"
            )

        print("-" * 45)
        print(f"TOTAL: {earned:g}/{possible:g} points")

        if possible:
            percentage = earned / possible * 100
            print(f"Percentage: {percentage:.1f}%")

        return earned

    def reset_score(self):
        """Clear all recorded DSA scores."""
        self.scores.clear()
        print("DSA score has been reset.")


# Create the checker object used in notebook calls like p.dsa(...) and p.score().
p = Practice()
