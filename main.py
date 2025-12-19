from stats import get_num_chars, get_num_words, sort_chars
from sys import argv, exit


def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()


def main():
    if len(argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        exit(1)

    file_path = argv[1]

    content = get_book_text(file_path)
    word_count = get_num_words(content)
    char_count = get_num_chars(content)
    alphabet_count = sort_chars(get_num_chars(content))

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for char in alphabet_count:
        if char["char"].isalpha():
            print(f"{char['char']}: {char['num']}")


main()
