from stats import get_num_words, get_num_chars, chars_dict_to_sorted_list
import sys

def print_report(book_path: str, word_count: int, sorted_list: tuple(str, int)):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for tup in sorted_list:
        if tup[0].isalpha():
           print(f"{tup[0]}: {tup[1]}")
    print("============= END ===============")

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents
   
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book = get_book_text(book_path)
    char_occurence = (get_num_chars(book))
    print_report(book_path, get_num_words(book), chars_dict_to_sorted_list(char_occurence))


main()
