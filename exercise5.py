def word_frequency_to_file(input_filename, output_filename):
    try:
        word_counts = {}
        with open(input_filename, 'r') as file:
            for line in file:
                words = line.split()
                for word in words:
                    word = word.lower()
                    if word in word_counts:
                        word_counts[word] += 1
                    else:
                        word_counts[word] = 1
       
        with open(output_filename, 'w') as output_file:
            for word, count in word_counts.items():
                output_file.write(f"{word}: {count}\n")
       
        print(f"Word frequency saved to {output_filename}")
   
    except FileNotFoundError:
        print(f"File '{input_filename}' not found.")
word_frequency_to_file("story.txt", "results.txt")


from collections import Counter

def word_frequency_to_file(input_filename, output_filename):
    try:
        with open(input_filename, 'r') as file:
            words = file.read().lower().split()
            word_counts = Counter(words)
       
        with open(output_filename, 'w') as output_file:
            for word, count in word_counts.items():
                output_file.write(f"{word}: {count}\n")
       
        print(f"Word frequency saved to {output_filename}")
   
    except FileNotFoundError:
        print(f"File '{input_filename}' not found.")
word_frequency_to_file("story.txt", "results.txt")