def count_unique_words(filename):
    word_dict = {}
    special_chars = ".,';?!\n"
    with open(filename) as f:
        for line in f:
            line = line.lower()
            for c in special_chars:
                line = line.replace(c, "")
            words = line.split(" ")
            for word in words:
                if word not in word_dict: # if its the first time, I add it
                    word_dict[word] = 1
                else: # otherwise i increase the counter
                    word_dict[word] = word_dict[word] + 1
    return word_dict

def get_most_frequent_words(word_dict):
    common_words = []
    frequencies = list(word_dict.values())
    frequencies.sort(reverse=True)
    frequencies = frequencies[:10] # just care about the 10 most common
    for freq in frequencies:
        for key, value in word_dict.items():
            if freq == value:
                common_words.append(f"{key}: {value}")
                word_dict.pop(key)
    return common_words

print("Unique words in Great Gatsby:", len(count_unique_words("books.txt")))
unique_words = count_unique_words("books.txt")
print(get_most_frequent_words(unique_words))
