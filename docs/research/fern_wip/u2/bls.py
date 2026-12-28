import sys; sys.path.insert(0,'tools')
from common import *
o=Original(); F=load_functions()
def bls(a):
    a=int(a,16); n=F[a] if isinstance(F,dict) else 0; d=o.read(a,n); r=[]
    for i in range(0,len(d),4):
        w=struct.unpack('>I',d[i:i+4])[0]
        if w>>26==18 and w&1:
            t=w&0x3fffffc; t-= (t&0x2000000)<<1; r.append('%08x'%(a+i+t))
    return r
if __name__=='__main__':
    for x in sys.argv[1:]: print(x,' '.join(bls(x)))
