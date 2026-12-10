import re

text = "price is $700 and $900"

pattern = r"*(?<=\$)\d+"

result = re.findall(pattern,text)

print(result)