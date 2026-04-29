name = input("상품 이름을 입력하시오: ")
price = int(input("상품 가격을 입력하시오: "))
num = int(input("수량을 입력하시오: "))
total = price * num
print(name,"의 총 금액은 " , total, "원 입니다" )
print(name+"의 총 금액은 " + str(total) + "원 입니다" )
print(f"(name) 의 총 금액은 (total)")
# print 안에서 f는 f-string이라하며 포멧 문자열
#  ==>f" (변수 값)      ""
# 숫자 -> 문자로 변환 : str
# 문자 -> 정수로 변환 : int
# 정수 -> 실수로 변환 : float (실수는 float만 있음 (8바이트))
#  문자를 아스키 코드로 변환 : ord , 아스키 코드를 문자형으로 변환 : chr
