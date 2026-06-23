from incomplete_main import get_numbers_of_arch_users

TestCase = tuple[list[str], int]

run_cases: list[TestCase] = [
    (["Arch", "Ubuntu", "Windows", "MacOS", "Arch", "Fedora"], 2),
]

submit_cases: list[TestCase] = run_cases + [
    (["Ubuntu", "Windows", "MacOS", "Fedora"], 0),
    (["Arch", "Arch", "Arch"], 3),
    ([], 0),
    (["arch", "Arch", "ARCH"], 1),
]


def test(os_list: list[str], expected: int) -> bool:
    print("---------------------------------")
    print(f"Inputs: {os_list}")

    result = get_numbers_of_arch_users(os_list)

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
