"""#Question number 1
name=input("Enter ur Name:")
id=input("Enter ur id:")
sa=int(input("Enter ur salary:"))
#Question number 2
if sa<=25000:
  sa=sa+1000
  a={id:(name,sa)}
print(a)
#Question number 3
emp={1:("Rakshit",25000),2:("Navneet",30000),3:("Aryan",360000),4:("Dhery",29000)}
for i in emp.keys():
  if emp[i][1]<=25000:
    print({i:emp[i]})
#Question number 4
a=input("Enter ur keys:")
b=input("Enter words:")
b=dict.fromkeys(a)
print(b)
#OR 
s = "apple mango apple orange orange apple guava mango mango"
words = s.split()
freq = {}

for w in words:
    freq[w] = freq.get(w, 0) + 1

for w, c in freq.items():
    print(w, ":", c)"""
#OR
text = input("Enter a string: ")

# Split the string into words
words = text.split()

# Create an empty dictionary
freq = {}

# Count frequency of each word
for word in words:
    word = word.lower()   # optional: make counting case‑insensitive
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

# Display the result
print("Word Frequency:")
for word, count in freq.items():
    print(word, ":", count)