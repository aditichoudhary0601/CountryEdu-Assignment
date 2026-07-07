def getPermutations(arr) :
    if not arr:
        return []
    permutations = [[arr[0]]]
    
    for word in arr[1:] :
        new_permutations = []
        for p in permutations:
            for i in range(len(p) + 1):
                new_p = p[:i] + [word] + p[i:]
                new_permutations.append(new_p)
            permutations = new_permutations
    return ["".join(p) for p in permutations]
    
s = "wordgoodgoodwordbest"
words = ["good", "word", "best", "word"]
allPermutations = getPermutations(words)
length = len(allPermutations[0])
output = []

i = 0
while i <= (len(s) - length) :
    word = s[i: (i + length)]
    if word in allPermutations:
        output.append(i)
    i += 1

print(output)
 
