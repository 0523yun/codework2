#实验2-1：编写程序，计算并输出方程的实数根。
#要求：输入一元二次方程 ax2+bx+c=0 的参数 a,b,c，计算并输出方程的实数根（结果保留两位小数）。
#若方程没有实数根，输出“方程没有实数根”

import math
try:
    a=eval(input("请输入a:"))
    b=eval(input("请输入b:"))
    c=eval(input("请输入c:"))
    delta=b*b-4*a*c
    if delta>0:
        x1=(-b+math.sqrt(b*b-4*a*c))/(2*a)
        x2=(-b-math.sqrt(b*b-4*a*c))/(2*a)
        print("方程的根是：{:.2f}和{:.2f}".format(x1,x2))
    elif delta==0:
        x1=(-b-math.sqrt(b*b-4*a*c))/(2*a)
        print("方程的根是：{:.2f}".format(x1))
    else:
        print("方程没有实数根")
except NameError:
    print("请输入正确整数")
