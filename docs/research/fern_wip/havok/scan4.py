import sys,re,struct
sys.path.insert(0,'tools')
f=open('orig/EBOOT.elf','rb').read()
# program headers
eh=struct.unpack('>16sHHIQQQIHHHHHH',f[:64]); po,pe,pn=eh[5],eh[9],eh[10]
seg=[struct.unpack('>IIQQQQQQ',f[po+i*pe:po+i*pe+56]) for i in range(pn)]
s=[x for x in seg if x[0]==1 and x[1]&1][0]; off,va,sz=s[2],s[3],s[5]
w=struct.unpack('>%dI'%(sz//4),f[off:off+sz//4*4])
m={}
for l in open('/home/user/land/build/check.log'):
    g=re.match(r'.*?\b(0[01][0-9a-f]{6})\b.*MATCH',l)
    if g: m[int(g.group(1),16)]=1
import bisect
A=sorted(int(l[:8],16) for l in open('/home/user/land/build/check.log') if re.match(r'[0-9a-f]{8} ',l))
n=0
for i in range(len(w)-3):
    if w[i]>>26==18 and w[i]&3==1:
        j=i+1
        if w[j]==0x60000000: j+=1
        x=w[j]; op=x>>26; ra=(x>>16)&31
        if op in(32,34,40,42,48,50) and ra==3 and (x&0xffff)<0x8000:
            a=va+4*i; k=A[bisect.bisect_right(A,a)-1]
            if 0xc80000<a<0x1016000: n+=1; print("M" if k in m else "-",'%08x in %08x -> op%d %d'%(a,k,op,x&0xffff))
print(n)
