from n65 import *
s=open(S+'/ty/00bde764_028.cpp').read(); J=[]
K=['((void (*)(long long))((void**)*(void**)p)[3])(h)','((void (*)(long long))((void**)*(void**)p)[3])((u32)p)','((void (*)(P*))((void**)*(void**)p)[3])(p)','p->destroy()','((void (*)(u32))((void**)*(void**)p)[3])((u32)p)','((void (*)(long long))((void**)*(void**)q)[3])(h)','kl(h, p)','((void (*)(long long))((void**)*(void**)(u32)h)[3])(h)','((void (*)(P*))((void**)*(void**)p)[3])((P*)(u32)h)','((Pb*)p)->destroy()','((Pb*)(u32)h)->destroy()']
s=s.replace('extern "C" int fn_00bde764','static inline void kl(long long h, void* p) { ((void (*)(long long))((void**)*(void**)p)[3])(h); }\nextern "C" int fn_00bde764')
p=s.split('KILL;')
print(len(p))
for t in itertools.product(range(len(K)),repeat=3):
    if len(set(t))==3 and 0 not in t: continue
    J.append((p[0]+K[t[0]]+';'+p[1]+K[t[1]]+';'+p[2]+K[t[2]]+';'+p[3],t))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:12],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
open(S+'/bdk.cpp','w').write(J[R[0][2]][0])
