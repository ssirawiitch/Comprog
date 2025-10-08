def str2hms(hms_str):
 # คนื จ ำนวนชั่วโมง นำทีและวนิ ำที ที่ดึงมำจำกสตริง hms
 # เชน่ str2hms("10:03:29") ได้ 10,3,29
   t = hms_str.split(':')
   return int(t[0]),int(t[1]),int(t[2])

def hms2str(h,m,s):
 # คืนสตริงในรูปแบบ HH:MM:SS ที่น ำจ ำนวนชั่วโมง นำที และวินำทีมำจำก h,m และ s 
 # เชน่ hms2str(10,3,29) ได้ "10:03:29"
    return ('0'+str(h))[-2:] + ':' + \
 ('0'+str(m))[-2:] + ':' + \
 ('0'+str(s))[-2:]

def to_sec(h,m,s):
    return (h*60*60)+(m*60)+s

def to_hms(s) :
    h=s//3600
    m=(s%3600)//60
    s=(s%3600)%60
    return (h,m,s)

def diff(h1,m1,s1,h2,m2,s2):
    t1=(h1*60*60)+(m1*60)+s1
    t2=(h2*60*60)+(m2*60)+s2
    dt = t2 - t1
    dh = dt // (60*60)
    dt -= dh * 60*60
    dm = dt // 60
    dt -= dm*60
    ds = dt
    return (dh,dm,ds)

def main():
    hms_start = input()
    hms_end = input()
    def str2hms(hms_start):
        t = hms_start.split(':')
        return(3600*int(t[0]))+(int(t[1])*60)+int(t[2])
    def str2hms(hms_end):
        a = hms_end.split(':')
        return (int(a[0])*3600)+(int(a[1])*60)+int(a[2])
    
    x=-str2hms(hms_start)+str2hms(hms_end)
    hour=x//3600
    minute=(x%3600)//60
    second=(x%3600)%60

    print(('0'+str(hour))[-2:] + ':' + ('0'+str(minute))[-2:] + ':' +  ('0'+str(second))[-2:])

    
exec(input())
  

