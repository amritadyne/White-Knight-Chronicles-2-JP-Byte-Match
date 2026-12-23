import struct,os; from common import *; from purity import purity
F=load_functions(); M={int(l[:8],16) for l in open('/home/user/land/build/check_base27.log') if ' MATCH' in l}; o=Original()
def calls(a):
    w=struct.unpack('>%dI'%(F[a]//4),o.read(a,F[a]//4*4)); T=[]
    for i,x in enumerate(w):
        if x>>26==18 and x&1:
            t=x&0x3fffffc; t-=0x4000000 if t&0x2000000 else 0; T.append(a+4*i+t)
    return T
if __name__=='__main__':
    print(' '.join('%08x'%a for a,n in sorted(F.items(),key=lambda z:z[1]) if a not in M and n<=1600 and {0x41b4c,0x41bd0}&set(calls(a))))
