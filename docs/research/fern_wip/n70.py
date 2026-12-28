from n65 import *
s=open(S+'/ty/00bde764_028.cpp').read(); J=[]
K=['((void (*)(long long))((void**)*(void**)p)[3])(h)','((void (*)(long long))((void**)*(void**)p)[3])((u32)p)','p->destroy()','((Pb*)(u32)h)->destroy()']
lc=re.search(r'if \(!p->c_\) \{ KILL; return 0; \}\n(.*?)    return 1;\n  \}\n  return 0;\n',s,re.S); lk=lc[1]
LC=[lc[0],'if (p->c_) { '+lk+' return 1; } KILL; return 0;\n } return 0;\n','if (p->c_) { '+lk+' return 1; } KILL; }\n return 0;\n','if (p->c_) { '+lk+' } else { KILL; return 0; } return 1; }\n return 0;\n']
bc=re.search(r'if \(!p->b_\) \{ KILL; return 0; \}\n',s)[0]
def nest(l): # b_ nested positive
    i=s.index(bc); return None
for li,l in enumerate(LC):
  for bi in (0,1,2):
    x=s.replace(lc[0],l)
    if bi==1: # c alloc nested in if (b_)
        i=x.index(bc); j=x.rindex('return 0;\n}')
        if j is None: continue
        inner=x[i+len(bc):j]; k=inner.rindex('}'); x=x[:i]+'if (p->b_) { '+inner[:k]+' } KILL; return 0; }\n'+x[j:]
    if bi==2: x=x.replace(bc,'if (p->b_ == 0) { KILL; return 0; } else {}\n')
    p=x.split('KILL;')
    if len(p)!=4: print('len',len(p)); continue
    for t in itertools.product(range(4),repeat=3): J.append((p[0]+K[t[0]]+';'+p[1]+K[t[1]]+';'+p[2]+K[t[2]]+';'+p[3],(li,bi)+t))
TT=T[-34:]
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde764',k,x,['-O2','-fno-exceptions','-fpermissive'])
    if q=='x': return (9999,9999,n,k)
    return (bat.sc(TT,q[1][-34:]),bat.sc(T,q[1]),n,k)
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:8],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1]); print(sorted(R,key=lambda r:r[1])[:4])
open(S+'/bdk.cpp','w').write(J[R[0][3]][0])
