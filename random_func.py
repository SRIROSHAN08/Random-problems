import random
def choose():
    words=["electronics","safe","jungle","wizard","soldiers","strawberry","adventure","butterfly","horsepower","brilliant","spacecraft","waterfall","apple","tiger", "flame", "ghost", "blanket", "rainbow", "thunder", "monster", "butterfly", "adventure"]
    randomword=random.choice(words)
    return (randomword)

def jumbled(word):
    shuffle="".join(random.sample(word,len(word)))
    return shuffle
a=choose()
print(jumbled(a))