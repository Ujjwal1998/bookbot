import sys

from stats import get_num_words, get_char_stats, format_char_stats

def get_book_text(fpath):
    with open(fpath) as f:
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv) == 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    fpath = sys.argv[1]
    content = get_book_text(fpath)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {fpath}")
    print("----------- Word Count ----------")
    print(f"Found {get_num_words(content)} total words")
    print("--------- Character Count -------")
    stats = get_char_stats(content)
    formatted_content = format_char_stats(stats)
    for stat in formatted_content:
        print(f"{stat['char']}: {stat['num']}")
    print("============= END ===============")


if __name__ == "__main__":
    main()
