def shortest_string(words):
    return min(words, key=len)
#
words = ["code", "backend", "ai", "circle"]
print(shortest_string(words))