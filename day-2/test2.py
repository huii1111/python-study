i=2000
la=3000
ca=3500

a=int(input("아메리카노 판매개수를 입력하세요: "))
b=int(input("카페라떼 판매개수를 입력하세요: "))
c=int(input("카푸치노 판매개수를 입력하세요: "))

sales= i* a
sales= sales+ la* b
sales= sales+ ca* c
print("총 매출은", sales, "입니다.")