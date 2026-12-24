def alphabet_first(words):
    if words is None or len(words)==0:
       print("Invalid")
    else:
        first = words[0]
        for i in range(1, len(words)):
            if words[i] < first:
                first = words[i]

    return first


words_list = ["sathya", "anbu", "guru", "gowtham", "maddy"]
words_list = []
result = alphabet_first(words_list)

print("First:", result)