data=[77,61,55,105,212,100,105,95,89,27,31,45,62,65,25,68,91,93,85,71,66,111,115,101,92,95,100,112,102,94,78,81,91,90,80,107,102,95,87,81]
data.sort()

first=(len(data)*1/4)+1
med=(len(data)*2/4)+1
third=(len(data)*3/4)+1
IQR=data[int(third)-1]-data[int(first)-1]
uf = data[int(third)-1] + (1.5*IQR)
lf = data[int(first)-1] - (1.5*IQR)
print(f"1st:{first}\nmed:{med}\n3rd:{third}\nIQR:{IQR}\nUpper Fence:{uf}\nLower Fence:{lf}")