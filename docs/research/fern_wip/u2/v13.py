import sys; sys.argv=['x','1']
import fg; from fg import *
CUR[0]='00bef9a0'; T=bat.target('00bef9a0'); K=[('A','m2','nc','A',('y','g','-'),'-','a','-','rq','val','r','rr','gnr','-','r','1','w'),('A','r','nn','A',('y','yy','-'),'-','a','-','-','val','v','-','gnr','-','r','1','w3'),('b5', 'i9', 'nc', '-', ('w', 'gk', 'k'), '-', 'n2', 'ref', 'kv', 'val', 'r', 'rr', 'gnr', '-', 'r', '1', 'w3m')]
C=' %s(const %s& o) : a(o.a), b(o.b), c(o.c), d(o.d) {}'%(('resource_ref',)*2); O=' resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; }'
F={'bc':'u32 a; void* b; void* c; u8 d;','b':'u32 a; void* b; u32 c; u8 d;','c':'u32 a; u32 b; void* c; u8 d;','ab':'void* a; u32 b; void* c; u8 d;','f':'float a; u32 b; u32 c; u8 d;'}
Z=[]
for f,b in F.items():
  for q,x in (('co',C+O),('c',C),('o',O),('-','')):
    VTG['00bef9a0']='struct resource_ref { '+b+x+' };'
    for i,k in enumerate(K):
        r=compf('00bd4e7c',i,grow_src(k),['-O2'])
        if r!='x': Z.append((bat.sc(T,r[1]),len(r[1]),f,q,i))
print(sorted(Z)[:10])
