
sentence = input("Enter a sentence: ")

words = sentence.split()
word_counts = {}

for word in words:
    word_counts[word] = word_counts.get(word, 0) + 1

for word, count in word_counts.items():
    print(word, ":", count)
