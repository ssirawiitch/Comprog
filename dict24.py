x={" ":0,"a":2,"b":22,"c":222,"d":3,"e":33,"f":333,"g":4,"h":44,"i":444,"j":5,"k":55,"l":555,"m":6,"n":66,"o":666,"p":7,"q":77,"r":777,"s":7777,"t":8,"u":88,"v":888,"w":9,"x":99,"y":999,"z":9999}
reverse_x={value:key for key,value in x.items()}  #ทำแบบนี้ได้ก็ต่อเมื่อไม่มีค่า value ซ้ำกันเลยซักตัว

def text2keys( text ):
    ans=""
    text=text.lower()
    for i in text:
        if i in x:
            ans=ans+str(x[i])+" "
    return ans

def keys2text( keys ):
    keys=keys.split()
    ans=""
    for i in keys:
        if int(i) in reverse_x:
            ans=ans+str(reverse_x[int(i)])
    return ans

exec(input().strip())