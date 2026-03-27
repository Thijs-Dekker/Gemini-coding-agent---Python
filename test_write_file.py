from functions.write_file_content import write_file

def main():
    result_lorem = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(
        f"Result for lorem.txt:\n"
        f"{result_lorem}")
    result_pkg_more_lorem = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(
        f"Result for morelorem.txt:\n"
        f"{result_pkg_more_lorem}")
    result_temp = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(
        f'Result for "/tmp/temp.txt":\n'
        f"{result_temp}"
    )
    
if __name__ == "__main__":
    main()
