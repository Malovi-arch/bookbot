import sys
if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
from stats import bookbot_title
print("============ BOOKBOT ============")
print(f"{bookbot_title(sys.argv[1])}")
from stats import num_words
print("----------- Word Count ----------")
print(f"Found {num_words(sys.argv[1])} total words")
from stats import num_chars
print("--------- Character Count -------")
from stats import formatting
formatting(num_chars(sys.argv[1]))
print("============= END ===============")