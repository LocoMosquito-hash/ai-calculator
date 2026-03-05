from functions.write_file import write_file

def main():
    result_write = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f"Result for 'calculator/lorem.txt':\n{result_write}")
    result_write = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f"Result for 'calculator/pkg/morelorem.txt':\n{result_write}")
    result_write = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f"Result for 'calculator/tmp/temp.txt':\n{result_write}")
    # result_write = write_file("calculator", "../")
    # print(f"Result for '../':\n{result_write}")




if __name__ == "__main__":
    main()
