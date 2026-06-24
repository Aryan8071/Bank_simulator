import random
 
def captcha():
    nums=list(range(10))
    letters=list('abcdefghijklmnopqrstuvwxyz')
    cap=random.choices(nums+letters+nums+nums,k=4)
    s=''
    for i in cap:
        s+=str(i)
        s+=" "                                                                                           
    return s
    
print(captcha())