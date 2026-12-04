text = "programming is awesome"
vowels = "aeiou"
count=0
for x in text:
    if x.lower() in vowels:
        count+=1
print(count)