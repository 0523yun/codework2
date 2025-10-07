import math
a=float(input("请输入a边长："))
b=float(input("请输入b边长："))
c=float(input("请输入c边长："))
p=(a+b+c)/2
S=math.sqrt(p*(p-a)*(p-b)*(p-c))
print("三角形的面积是{:>2f}".format(S))
