from n65 import *
s=open(S+'/ty/00bde764_038.cpp').read(); J=[]
HE=['((P*)(u32)h)->he()','((P*)(int)p)->he()','((P*)(u32)p)->he()','((const P*)(const void*)p)->he()','he2(p)','he3(p)','he4((u32)p)','q->he()','((P*)(unsigned long)p)->he()','((P*)(void*)p)->he()']
s=s.replace('#define KILL','static inline bool he2(const P* t) { return !(t->b_ || t->c_); }\nstatic inline bool he3(P* t) { return !(t->b_ || t->c_); }\nstatic inline bool he4(int t) { return !(((P*)t)->b_ || ((P*)t)->c_); }\n#define KILL')
lc=re.search(r'if \(!p->c_\) \{ KILL; return 0; \}\n(.*?)    return 1;\n',s,re.S); lk=lc[1]
LC=[lc[0],'if (p->c_) { '+lk+' return 1; } KILL; return 0;\n','if (p->c_ != 0) { '+lk+' return 1; } else { KILL; return 0; }\n']
KL=['((void (*)(long long))((void**)*(void**)p)[3])(h)','((void (*)(long long))((void**)*(void**)q)[3])(h)','((Pb*)p)->destroy()','((Pb*)(u32)h)->destroy()']
a0=re.search(r'void\* m = fn_0002baf8.*?p->a_ = \(Ob\*\)m;',s)[0]
AS=[a0,'p->a_ = new (10) Ob(z, (void*)w);','Ob* m = (Ob*)fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); p->a_ = m;','p->a_ = (Ob*)fn_0002baf8(208, K(10)); if (p->a_) ct(p->a_, &z, w);']
for hi,he in enumerate(HE):
  for li,l in enumerate(LC):
    for ki,k in enumerate(KL):
      for ai,a in enumerate(AS):
        y=s.replace(HE[0],he).replace(lc[0],l).replace('#define KILL '+KL[0],'#define KILL '+k).replace(a0,a)
        J.append((y,(hi,li,ki,ai)))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
for z in range(4): print(z,[[r for r in R if r[1][z]==v][0][:2] for v in range([10,3,4,4][z])])
open(S+'/bdi.cpp','w').write(J[R[0][2]][0])
