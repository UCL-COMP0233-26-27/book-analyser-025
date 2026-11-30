import pytest

from book_analyser.analyser import (
    process_words,
    read_book,
    visualise_word_values,
    word_value,
)


def test_empty_file(tmp_path):
    book = tmp_path / "empty.txt"
    book.write_text("", encoding="utf-8")
    text = read_book(book)
    assert process_words(text) == []     
    assert word_value("") == 0            
    with pytest.raises(ValueError):     
        visualise_word_values(process_words(text))

def test_only_vowels():
    assert word_value("aeiou") == 0
    assert process_words("AEIOU") == [0]

def test_punctuation():
    expected = 12 + 20 + 19               
    assert process_words("l.t,s!") == [expected]

def test_numbers():
    assert word_value("123") == 0
    assert process_words("l1t2s3") == [12 + 20 + 19]

def test_emoji(tmp_path):
    book = tmp_path / "emoji.txt"
    book.write_text("😀", encoding="utf-8")
    text = read_book(book)               
    assert word_value("😀") == 0
    assert process_words(text) == [0]