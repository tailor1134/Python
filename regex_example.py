import re
pattern = r"[a-z]\d+"
text = "a123"

# Check if the pattern matches the text
match = re.match(pattern, text)
print(bool(match))

# Find all matches in a longer string
text2 = "x1 y22 wer 234 z333"
matches = re.findall(pattern, text2)
print(matches)



import re
pattern = r"foot(?=bar)"
text = "foobar"
match = re.search(pattern,text)
print(f"match found :{bool(match)}")