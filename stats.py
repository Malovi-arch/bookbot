def sort_on(items):
    return items["num"]
def bookbot_title(b):
    return f"Analyzing book found at {b}..."
def num_chars(c):
    list_chars = list(get_book_text(f"{c}").lower())
    chars = {}
    for char in list_chars:
        chars[char] = chars.get(char, 0) + 1
    list_dict = [{"char": f"{k}", "num": v} for k, v in chars.items()]
    return list_dict
def sorting(s):
    s.sort(key=sort_on,reverse=True)  
    return s
def num_words(w):
    words = get_book_text(f"{w}").split()
    return len(words)
def formatting(f):
    for item_dict in sorting(f):
        char_out = item_dict.get("char", "N/A")
        num_out = item_dict.get("num", "N/A")
        if char_out.isalpha():
            print(f"{char_out}: {num_out}")
        continue
def get_book_text(f):
    with open(f) as r:
        file_contents = r.read()
        return file_contents