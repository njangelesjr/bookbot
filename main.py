from stats import get_number_of_words, get_book_text, count_character_instances, sort_list_by_character_count
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_path = sys.argv[1]
    print(f"============ BOOKBOT ============\nAnalyzing book found at {file_path}...")
    book_text = get_book_text(file_path)
    number_of_words = get_number_of_words(book_text)
    character_instances = count_character_instances(book_text)
    sorted_by_count = sort_list_by_character_count(character_instances)

    print("----------- Word Count ----------")
    print(f"Found {number_of_words} total words")
    # print(character_instances)

    print("--------- Character Count -------")
    for i in range(len(sorted_by_count)):
        char_dictionary = sorted_by_count[i]
        print(f"{char_dictionary["character"]}: {char_dictionary["count"]}")
    print("============= END ===============")
main()