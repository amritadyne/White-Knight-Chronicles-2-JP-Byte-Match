import bat,os,re
from swd import *
S=os.environ['S'];os.makedirs(S+'/q2',exist_ok=True)
def tr(src,a0,a,sub):
    z=open(S+'/'+src).read().replace('fn_'+a0,'fn_'+a)
    for x,y in sub: assert x in z; z=z.replace(x,y)
    r=compf('fn_'+a,1,z,['-O2']); sc=bat.sc(bat.target(a),r[1]); print(a,sub,sc)
    return sc,z
def sizes(a0,src,al,mk,cm):
    for a in al.split():
        for n in SZ:
            z=open(S+'/'+src).read().replace('fn_'+a0,'fn_'+a); z=mk(z,n); r=compf('fn_'+a,1,z,['-O2']); 
            if r!='x' and bat.sc(bat.target(a),r[1])==0: print(a,n); open(S+'/q2/sg_%s.cpp'%a,'w').write(cm+z); break
        else: print(a,'none')
SZ=[8,320,328,16,32,48,12,4,20,24,1024,64,128]
C1='// Index-linked pool: puts one item back on the free list.\n'
C2='// Index-linked pool: takes the first free item.\n'
if __name__=='__main__':
    m=set(open(S+'/m_now.txt').read().split())
    from bls import F
    SZ+=[x for x in range(4,2000,4) if x not in SZ]
    for a in ('00c15bcc','00c17410','00c17e90','00c1bfbc','00c15a68','00c17c64'):
        t=bat.target(a); print(a,[x for x in t if 'ori r12' in x or 'lis r12' in x or 'mulli' in x or 'mulhwu' in x or '29,3,31' in x])
