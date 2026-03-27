from functions.get_files_info import get_files_info

def main():
    result_dot = get_files_info("calculator", ".")
    print(
        f"Result for the current directory:\n"
        f"{result_dot}")
    result_pkg = get_files_info("calculator", "pkg")
    print(
        f"Result for 'pkg' directory:\n"
        f"{result_pkg}")
    result_bin = get_files_info("calculator", "/bin")
    print(
        f"Result for '/bin' directory:\n"
        f"{result_bin}")
    result_dots_slash = get_files_info("calculator", "../")
    print(
        f"Result for '../' directory:\n"
        f"{result_dots_slash}")

if __name__ == "__main__":
    main()