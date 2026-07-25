l = [1,2,3,2,3,1,2,3,4,5,8,5,7,4]
freq = {}
for i in l:
    freq[i] = freq.get(i,0)+1
print(freq)