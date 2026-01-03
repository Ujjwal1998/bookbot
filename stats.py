def get_num_words(data):
    words = data.split()
    return len(words)

def get_char_stats(data):
    chars = {}
    for char in data:
        if char.isalpha():
            if char.lower() not in chars:
                chars[char.lower()] = 1
            else:
                chars[char.lower()] += 1
    return chars

def sort_on(items):
    return items["num"]

def format_char_stats(data):
    stats = []
    for k,v in data.items():
        current = {}
        current["char"] = k
        current["num"] = v
        stats.append(current)
    stats.sort(reverse=True, key=sort_on)
    return stats
