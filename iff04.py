def is_mobile_number(number):
    c=["06","08","09"]
    x=True
    if len(number) !=10:
        return False
    elif number[0:2] not in c:
        return False
    else:
        return x

exec(input())