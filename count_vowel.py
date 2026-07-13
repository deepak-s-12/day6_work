def count_vowel(text):
    count=0
    for i in text.lower():
        if i in "aeiou":
            count+=1
    return count
a=input("enter a string to check vowel:")
print(count_vowel(a))
