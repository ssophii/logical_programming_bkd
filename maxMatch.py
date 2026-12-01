import nltk
from nltk.corpus import words

nltk.download('words')
string = "thisisinsane"
tokens = []
lowercaseCorpus = [x.lower() for x in words.words()]
i = 0
while i < len(string):
    maxWord = ""
    for j in range(i, len(string)):
        tempWord = string[i:j+1]
        if tempWord in lowercaseCorpus and len(tempWord) > len(maxWord):
            maxWord = tempWord
    i = i+len(maxWord)
    tokens.append(maxWord)

print(tokens)