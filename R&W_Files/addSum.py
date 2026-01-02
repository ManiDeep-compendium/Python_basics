with open("D://data//input.txt","r") as mf, \
     open("D://data//output.txt","w") as wf:
    for line in mf:
     line1 = line.rstrip()
     nums = [int(num) for num in line1.split(",")]
     sumofNumsInline = str(sum(nums))
     wf.write(f"sum: {sumofNumsInline} | {line}")
