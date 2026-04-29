input_file = input("Enter input filename: ")
output_file = input("Enter output filename: ")

with open(input_file, 'r') as f:
    text = f.read()
    word_count = len(text.split())

with open(output_file, 'w') as f:
    f.write(f"Number of words: {word_count}")