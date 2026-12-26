import pk2
from pk2 import *
b=list(dict.fromkeys(F['00ad336c']))[201]; F.clear()
m=re.search(r'0x8001070a\); (.*?) sn\(',b)[1]; s=[x+';' for x in m.split(';') if x.strip()]; s=[x.strip() for x in s]; print(s)
L=[]
for i in range(len(s)):
    for j in range(len(s)):
        t=s[:]; x=t.pop(i); t.insert(j,x); L.append(b.replace(m,' '.join(t)))
        if i<j:
            for k in range(0,len(s),2):
                u=t[:]; y=u.pop(k); u.insert((k+3)%len(s),y); L.append(b.replace(m,' '.join(u)))
add('00ad336c',L)
if __name__=='__main__': run(300)
