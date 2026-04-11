def gcd(a,b):
    """计算两个数的最大公约数"""
    while b:
        a,b=b,a%b
    return a
num1 = int(input("请输入第一个数："))
num2 = int(input("请输入第二个数："))

reslut = gcd(num1,num2)
print(f"{num1}和{num2}的最大公约数是:{result}")