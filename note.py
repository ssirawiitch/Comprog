'''
สลับค่า key value in dict by 
value:key for key,value in dict.items()

เรียงค่าในdict by key โดย
x=sorted=(menus.items(), key=lambda x: x[0], reverse=False)

ดึงข้อมูลจากเวปใช้ import urllib.request

'\n'  ขึ้นบรรทัดใหม่
'\\'  \
"\'"  '
"\""  "
ใช้ \ นำหน้าเพื่อแสดง

s.find("o")  ไดด้ค่ามาเป็นตัวเลข index ที่มันอยู๋
ถ้าfind ไม่เจอจะแสดงค่า -1

'''
#ถ้าใช้ readline คำตอบจะออกมาเป็น string
#แต่ถ้าใช้ readlines คำตอบจะออกมาเป็น list
#sort() คือเรียงจากน้อยไปมาก
#sort(reverse=True) เรียงจากมากๆไปน้อบ

"""
t=[1,2,3,4]
print(t.index(2))  #เพื่อหา index ได้เลย
"""
#set ว่างคือ s=set() แต่ถ้า {} จะได้ dict ว่าง

"""
a=[1,2,3,4]
for i in sorted(a):  แบบนี้ถูก  เพราะคำสั่ง sorted มันสร้างlist ใหม่ขึ้นมาเบย คืนลิสใหม่
for i in a.sort(): แบบนี้ผิด   เพราะมันแค่เปลี่ยนข้อมูลเฉยๆ มันไม่ได้คืนอะไร
set เร็วกว่า list มากๆ
"""
#union |=
#intersection &=
#x=dict([(9,3),(2,4)])   จะได้ x คือ {9:3,2:4}

#dict สามารถ sort ได้โดยใช้ sorted(dict)แต่คำตอบจะออกมาแต่key ตัวอน่างการใช้ที่ถูก
#[(p[e],e)for e in sorted(p)[::-1] if p[e]!=0]
