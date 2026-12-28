exec(open(__import__('os').environ['S']+'/n74.py').read().split('WP=[')[0])
J=[]
HD=['P* p = q; P* p2 = p; long long h = (u32)p;','P* p = q; u32 h = (u32)q;','P* p = q; long long h = (u32)q;']
MK=['static inline Ob* mk(const Cf& y, void* w) { Cf z = y; void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); return (Ob*)m; }',
'static inline Ob* mk(Cf z, void* w) { void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); return (Ob*)m; }',
'static inline Ob* mk(const Cf& y, void* w) { return new (10) Ob(y, w); }',
'static inline Ob* mk(const Cf& y, void* w) { Cf z = y; return new (10) Ob(z, w); }',
'static inline Ob* mk(void* w, const Cf& y) { Cf z = y; void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); return (Ob*)m; }',
'static inline void* al() { return fn_0002baf8(208, K(10)); } static inline Ob* mk(const Cf& y, void* w) { Cf z = y; void* m = al(); if (m) ct(m, &z, w); return (Ob*)m; }',
'static inline Ob* ctr(void* m, const Cf& z, void* w) { if (m) ct(m, (Cf*)&z, w); return (Ob*)m; }\n#define mk(y, w) ctr(fn_0002baf8(208, K(10)), y, w)',
'static inline Ob* ctr(void* m, Cf z, void* w) { if (m) ct(m, &z, w); return (Ob*)m; }\n#define mk(y, w) ctr(fn_0002baf8(208, K(10)), y, w)',
'static inline Ob* ctr(void* w, Cf z, void* m) { if (m) ct(m, &z, w); return (Ob*)m; }\n#define mk(y, w) ctr(w, y, fn_0002baf8(208, K(10)))',
'static inline Ob* ctr(Cf z, void* w, void* m) { if (m) ct(m, &z, w); return (Ob*)m; }\n#define mk(y, w) ctr(y, w, fn_0002baf8(208, K(10)))']
CL=['Cf y; p->a_ = MK(y, (void*)c->w);','p->a_ = MK(Cf(), (void*)c->w);','Cf y; Cf z = y; p->a_ = MK(z, (void*)c->w);','Cf y; Cf z = y; Cfg const* cc = c; p->a_ = MK(z, (void*)cc->w);']
for mi,mk in enumerate(MK):
  for ci,cl in enumerate(CL):
    if mi==4: cl=re.sub(r'MK\((.*?), (\(void\*\).*?)\);',r'MK(\2, \1);',cl)
    cl=cl.replace('MK(','mk(')
    for di,d in enumerate(HD):
      for t_ in ('p','((P*)(u32)h)'):
        for hn in ('hi','he3'):
          y=b.replace(a0,cl).replace(HD[0],d).replace('hi(p)',hn+'('+t_+')')
          J.append((H+mk+'\n'+y,(mi,ci,di,t_,hn)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde764',k,x,['-O2','-fno-exceptions','-fpermissive'])
    if q=='x': return (9999,n,k,[])
    I=q[1]; return (bat.sc(T,I),n,k,[re.search(r'r1,(\d+)',y)[1] for y in I if re.match(r'addi r3,r1,\d+',y)])
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:8],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
for v in range(len(MK)): print(v,[r for r in R if r[1][0]==v][:1])
open(S+'/bdk.cpp','w').write(J[R[0][2]][0])
