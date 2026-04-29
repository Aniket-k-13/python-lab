a = int(input("Enter a decimal number: "))
binary = lambda x: bin(x)
octal = lambda x: oct(x)
hexa = lambda x: hex(x)

print("Binary:", binary(a))
print("Octal:", octal(a))
print("Hexadecimal:", hexa(a))
