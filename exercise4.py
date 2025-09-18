import string

def _normalize_token(token, case_sensitive=False):
    t = token.strip(string.punctuation)
    return t if case_sensitive else t.lower()


def find_word(filename, word, case_sensitive=False):

    target = word if case_sensitive else word.lower()

    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            for token in line.split():
                token_norm = _normalize_token(token, case_sensitive)
                if token_norm == target:
                    return True
    return False


#version 2
print(find_word('story.txt', 'Python'))
print(find_word('story.txt', 'Bitcoin'))


def find_word(filename, word):
    try:
        with open(filename, 'r') as file:
            for line in file:
                if word.lower() in [w.lower() for w in line.split()]:
                    return True
        return False
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return None
print(find_word("story.txt", "Python"))  # True
print(find_word("story.txt", "Bitcoin"))  # False