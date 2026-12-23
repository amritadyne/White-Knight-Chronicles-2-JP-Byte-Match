# list calls of each address without a nop after them
import sys
from chain import words,FS
for a in sys.argv[1:]:
    A=int(a,16); w=words(A,FS[A]//4); o=[]
    for i,x in enumerate(w):
        if x>>26==18 and x&3==1:
            t=x&0x3fffffc; t-=0x4000000 if t&0x2000000 else 0
            o.append('%x%s'%(A+4*i+t,'' if i+1<len(w) and w[i+1] in(0x60000000,0xe8410028) else '!'))
    print(a,*o)
