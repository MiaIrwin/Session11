
print([1, 2, 3].append("John"))
print("bubu"*2)
print(len(["abc", 2]))
print(2+3*2**2)

a = 2
b = 3
c = "abc"
print(a, b, c)
print(a, b, c, sep=",")
a += 2
a == 5
print(a)
print(c*(a-b))
d = c.find("b")
print(d)
print(d and b)
print(d == True)
e = str(a) + str(b) + str(c) + str(d)
print(e)
print(e[1::2])
print(e+e[::-1])

import requests

def download_book(url):
    """
    Downloads a book from a URL
    :param url: the url for the book
    :return: None
    """
    response = requests.get(url)
    print(response.status_code)
    # save the book
    with open("book.txt", "w") as f:
        f.write(response.text)

# download_book("https://www.gutenberg.org/cache/epub/64317/pg64317.txt")

def find_3_letter_words(book_name):
    """
    find 3 letter_words starting with B
    :param book_name: the file containing the book
    :return: None
    """
    unique_words = []
    special_chars = ",.?!;'\n"
    with open(book_name, "r", encoding="utf-8") as f:
        for line in f:
            # remove punctuation
            for c in special_chars:
                line = line.replace(c, "")
            # break down th eline into words
            words = line.split(" ")
            for word in words:
                if word not in unique_words and len(word) == 3 and word[0] == "b":
                    unique_words.append(word)
    print(unique_words)

# find_3_letter_words("book.txt")

def force_multiple_6():
    """
    Forces multiple of 6 number
    :return: int
    """
    while True:
        num = input("Please give me a multiple of 6: ")
        try:
            num = int(num)
            if num % 6 == 0:
                return num # we are returning the number
            else:
                print("At least you gave me a number. Try again, needs to be multiple of 6")
        except ValueError:
            print("Dont be smart, I need a number")

print(force_multiple_6())

