def print_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            print(line.rstrip('\n'))


print_file('sample.txt')