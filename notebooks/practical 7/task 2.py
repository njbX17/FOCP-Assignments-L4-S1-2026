# task: create set of unique letters from a sentence

sentence = "this is a sentence containing some letters"

# Use set comprehension to extract all unique characters
unique_letters = {x for x in sentence}
print(unique_letters)
