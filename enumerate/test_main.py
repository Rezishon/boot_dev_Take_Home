from incomplete_main import get_leaderboard

TestCase = tuple[list[str], list[str]]

run_cases: list[TestCase] = [
    (["Alice", "Bob", "Charlie"], ["1.Alice", "2.Bob", "3.Charlie"]),
]

submit_cases: list[TestCase] = run_cases + [
    (
        ["Zack", "Mario", "Luigi", "Bowser"],
        ["1.Zack", "2.Mario", "3.Luigi", "4.Bowser"],
    ),
    ([], []),
    (["LoneWolf"], ["1.LoneWolf"]),
    (["Twin1", "Twin2", "Twin1"], ["1.Twin1", "2.Twin2", "3.Twin1"]),
]


def test(players: list[str], expected: list[str]) -> bool:
    print("---------------------------------")
    print(f"Inputs: {players}")

    result = get_leaderboard(players)

    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    if result == expected:
        print("Pass")
        return True
    print("Fail")
    return False


def main() -> None:
    passed = 0
    failed = 0
    skipped = len(submit_cases) - len(test_cases)
    for test_case in test_cases:
        correct = test(*test_case)
        if correct:
            passed += 1
        else:
            failed += 1
    if failed == 0:
        print("============= PASS ==============")
    else:
        print("============= FAIL ==============")
    if skipped > 0:
        print(f"{passed} passed, {failed} failed, {skipped} skipped")
    else:
        print(f"{passed} passed, {failed} failed")


test_cases: list[TestCase] = submit_cases
if "__RUN__" in globals():
    test_cases = run_cases

main()
