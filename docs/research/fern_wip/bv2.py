import sys,struct,re,collections; sys.path.insert(0,'tools'); from common import *
F=load_functions(); o=Original(); m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}
W={a:struct.unpack(f'>{z//4}I',o.read(a,z)) for a,z in F.items()}
C=collections.Counter(); ex=collections.defaultdict(list)
for a,w in W.items():
    n=0
    for i in range(len(w)-3):
        x,y,z,b=w[i:i+4]
        if x>>26==31 and (x>>1)&0x3ff==87 and y>>26==31 and (y>>1)&0x3ff==215 and z>>26==14 and z&0xffff==1 and b>>26==18: n+=1
    if n:
        C[(a in m,a<0xbd0000)]+=1; ex[a in m].append((F[a],'%08x'%a,n))
print(C); print(sorted(ex[False])[:40]); print(ex[True][:10])
print(' '.join('%s:%d'%(b,a) for a,b,n in sorted(ex[False],key=lambda x:x[1])))
