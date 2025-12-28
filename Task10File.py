with open("abc.txt", "r") as f:
    words = f.read().split()
    for w in sorted(set(words)):
        print(w, ":", words.count(w))

