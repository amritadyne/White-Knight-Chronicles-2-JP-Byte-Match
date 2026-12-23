import sys,struct; sys.path.insert(0,'tools'); from common import *; import re
F=load_functions(); o=Original(); lo,hi=[int(x,16) for x in sys.argv[1].split('-')]
m={int(l[:8],16) for l in open('/home/user/land/build/check.log') if re.search(r'\bMATCH\b',l)}
for a in sorted(F):
    if lo<=a<hi:
        c=[]
        for i,x in enumerate(struct.unpack(f'>{F[a]//4}I',o.read(a,F[a]//4*4))):
            if x>>26==18 and x&1:
                d=x&0x3fffffc; d-=(d&0x2000000)<<1; c.append('%x'%(a+4*i+d))
        print('%x:%d%s ->'%(a,F[a],'=' if a in m else ''),' '.join(dict.fromkeys(c)))
