source = input("Enter source filename: ")
dest = input("Enter destination filename: ")

with open(source, 'r') as src, open(dest, 'w') as dst:
    dst.write(src.read())