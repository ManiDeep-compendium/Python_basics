def countNum(num=2):
     with open("D://data//input.txt", 'r') as f:
      ocuuerence =0
      for line in f:
        list1 = line.rstrip().split(',')
        if str(num) in list1:
         ocuuerence = ocuuerence +1
      return ocuuerence

print(countNum(8))