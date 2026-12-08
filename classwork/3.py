def countFreq(n):

  freq  = [0] * 10

  while (n != 0):
    last_dig = n % 10
    freq[last_dig] += 1
    n //= 10

  return freq

n = 1234154084000


res = countFreq(n)

for i in range (len(res)):
  if res[i] >= 3:
    print(f" {i} -> {res[i]}")

# arr =[]
# for i in range (len(res)):
#   if res[i] >= 3:
#     arr.append(i) 
# print(arr)