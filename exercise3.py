def count_words(filename):
    try:
        with open(filename, 'r') as file:
            word_count = 0
            for line in file:
                word_count += len(line.split())
            return word_count
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return None
print(count_words("story.txt"))