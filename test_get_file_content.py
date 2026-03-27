from functions.get_file_content import get_file_content

def main():
    result_lorem = get_file_content("calculator", "lorem.txt")
    print(
        f"Result for lorem.txt:\n"
        f"{result_lorem}")
    result_main = get_file_content("calculator", "main.py")
    print(
        f"Result for main.py:\n"
        f"{result_main}")
    result_calc = get_file_content("calculator", "pkg/calculator.py")
    print(
        f"Result for calculator.py:\n"
        f"{result_calc}")
    result_cat = get_file_content("calculator", "/bin/cat")
    print(
        f"Result for /bin/cat:\n"
        f"{result_cat}")
    result_not_existent = get_file_content("calculator", "pkg/does_not_exist.py")
    print(
        f"Result for does_not_exist.py:\n"
        f"{result_not_existent}")


if __name__ == "__main__":
    main()