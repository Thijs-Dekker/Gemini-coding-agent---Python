from functions.run_python_file import run_python_file

def main():
    run_calculator_instructions = run_python_file("calculator", "main.py")
    print(
        f"Result for calculator main.py:\n"
        f"{run_calculator_instructions}")
    run_calculator_3_5 = run_python_file("calculator", "main.py", ["3 + 5"])
    print(
        f"Result for 3 + 5:\n"
        f"{run_calculator_3_5}")
    run_calculator_tests = run_python_file("calculator", "tests.py")
    print(
        f'Result for calculator tests:\n'
        f"{run_calculator_tests}"
    )
    run_outside_working_dir = run_python_file("calculator", "../main.py")
    print(
        f"Results for ../main.py:\n"
        f"{run_outside_working_dir}"
    )
    run_non_existent = run_python_file("calculator", "nonexistent.py")
    print(
        f"Results for nonexistent.py:\n"
        f"{run_non_existent}"
    )
    run_non_python = run_python_file("calculator", "lorem.txt")
    print(
        f"Results for running txt file:\n"
        f"{run_non_python}"
    )
    
if __name__ == "__main__":
    main()
