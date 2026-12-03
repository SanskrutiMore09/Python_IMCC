def second_largest(numbers):
  list1= []
  for i in numbers :
    if i not in list1:
      list1.append(i)

  if len(list1) < 2 :
        return None
  
  largest = None
  slargest = None
  for i in list1:
    if largest is None or i>largest:
      slargest = largest
      largest = i
    elif slargest is None or i>slargest:
       slargest = i
      
  
  return slargest

numbers = [12, 45, 2, 45, 34, 10]
print(second_largest(numbers))