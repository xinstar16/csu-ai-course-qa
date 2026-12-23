import random

def menu():
    print("请选择：")
    print("1.计算器")
    print("2.猜数字")
    print("3.退出")

def cal_two():
    flag = True
    while flag:
        try:
            a = float(input("请输入第一个数字"))
            op = input("请输入运算符(四则)")
            b = float(input("请输入第二个数字"))
            flag = False
        except ValueError:
            print("输入有误")
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        try:
            return a / b
        except:
            return "除0错误"
    else:
        return "非四则运算符，无法计算"

def guess():
    target = random.randrange(0,1000)
    while True:
        try:
            s = int(input("请输入数字"))
            if s > target:
                        print("猜大了")
            elif s < target:
                print("猜小了")
            else:
                print("猜中了")
                break
        except ValueError:
            print("请输入正确数字")
       

while True:
    menu()
    try:
        me = int(input())
        if me != 1 and me != 2 and me != 3:
                print("请输入正确数字")
                continue
        elif me == 1:
            print("结果：",cal_two())
        elif me == 2:
            guess()
        elif me == 3:
            break 
    except ValueError:
        print("请输入正确数字")
   


    
    
            
    
    


    