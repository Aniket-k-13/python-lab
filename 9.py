# Two sample dictionaries
dict1 = {'name': 'Alice', 'age': 20}
dict2 = {'college': 'VIT Pune', 'year': 'First Year'}

# Concatenate using update() method
new_dict = dict1.copy()      # Copy dict1 to avoid changing the original
new_dict.update(dict2)       # Add contents of dict2 to new_dict

# Print the result
print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
print("Concatenated Dictionary:", new_dict)
