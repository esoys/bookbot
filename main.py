from stats import get_num_words
from stats import get_num_letter
from stats import sort_letter_count
import sys


if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)


def get_book_text(book_filepath):
    with open(book_filepath) as book:
        return str(book.read())


def main():
    book_text = get_book_text(sys.argv[1])
    num_words = get_num_words(book_text)
    get_num_letter(book_text)
    sorted_letters = sort_letter_count(get_num_letter(book_text))

    print(f"""
============ BOOKBOT ============
Analyzing book found at {sys.argv[1]}...
----------- Word Count ----------
Found {num_words} total words
--------- Character Count -------
    """)
    for letter in sorted_letters:
        print(f"{letter['char']}: {letter['num']}")


main()
