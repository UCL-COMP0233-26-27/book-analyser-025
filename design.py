import string
import matplotlib.pyplot as plt


def read_book(filename):
    with open(filename, encoding="utf-8") as file:
        text = file.read()
    return text


def get_words(text):
    text = text.lower()
    table = str.maketrans("", "", string.punctuation + string.digits)
    text = text.translate(table)
    return text.split()


VOWELS = "aeiou"


def word_value(word):
    total = 0
    for letter in word.lower():
        if letter in string.ascii_lowercase and letter not in VOWELS:
            total = total + ord(letter) - ord("a") + 1
    return total


def process_words(text):
    values = []
    for word in get_words(text):
        values.append(word_value(word))
    return values


def visualise_word_values(values):
    if len(values) == 0:
        raise ValueError("There are no words to plot")
    plt.hist(values, bins=range(min(values), max(values) + 2))
    plt.xlabel("Word value")
    plt.ylabel("Count")
    plt.title("Word values")
