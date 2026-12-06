def main():
  map = {}
  data = readIn()
  anw = 1
  i = 0 
  for num in data:
    if num in map:
      map[num] += 1
    else:
      map[num] = 1
  map_sorted = dict(sorted(map.items(), key = lambda item: item[1], reverse=True))
  
  
  for key, _ in map_sorted.items():
    anw *= int(key)
    i +=1
    if i == 3:
      break
  print(anw)   
  
def readIn():
  with open("in.txt", "r") as file:
    data = file.read().split()
  return data
  
  
  
main()
