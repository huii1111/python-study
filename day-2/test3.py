p = int(input("투입한 돈: "))
b = int(input("물건값: "))

c=p-b

print("거스름돈: ",c)

d=c//500
e=c%500
f=e//100
print("500원 거스름돈의 개수: ",d)
print("100원 거스름돈의 개수: ",f)