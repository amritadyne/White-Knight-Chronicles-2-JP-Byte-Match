from n60 import *
B=[(x,n) for x,n in J if n[3]=='long' and n[4]==0 and n[1]<3]
J=[]
CR=[('static Ob* mk(Cf z, void* w) { return new (10) Ob(z, w); }','Ob::mk(Cf(), c->w)'),
('static Ob* mk(const Cf& y, void* w) { Cf z(y); return new (10) Ob(z, w); }','Ob::mk(Cf(), c->w)'),
('static Ob* mk(void* w, Cf z = Cf()) { return new (10) Ob(z, w); }','Ob::mk(c->w)'),
('static Ob* mk(void* w) { Cf y; Cf z = y; return new (10) Ob(z, w); }','Ob::mk(c->w)'),
('static Ob* mk(void* w) { Cf z = zr(); return new (10) Ob(z, w); }','Ob::mk(c->w)'),
('static Ob* mk(u32 w, Cf z) { return new (10) Ob(z, (void*)w); }','Ob::mk((u32)c->w, Cf())'),
('static Ob* mk(Cf z, void* w) { void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); return (Ob*)m; }','Ob::mk(Cf(), c->w)'),
('static void mk(Ob*& o, Cf z, void* w) { o = new (10) Ob(z, w); }','ASSIGN')]
for x,n in B:
  for ci,(d,e) in enumerate(CR):
    for rf in ('const Cf&','Cf'):
      for q in (0,1):
        y=x.replace('Ob(Cf, void*)','Ob(%s, void*)'%rf).replace('struct Ob {','static inline Cf zr() { Cf t; return t; }\nextern "C" void ct(void*, Cf*, void*) __asm__("fn_00bc4260");\nstruct Ob {').replace('static void* operator new(',d+' static void* operator new(')
        y=y.replace('p->a_ = new (10) Ob(Cf(), c->w);','p->a_ = %s;'%e if e!='ASSIGN' else 'Ob::mk(p->a_, Cf(), c->w);')
        if q: y=y.replace('p->he()','q->he()').replace('p->a_','q->a_').replace('p->b_','q->b_').replace('p->c_','q->c_')
        J.append((y,n[:3]+(ci,rf,q)))
J0=[(x,n) for x,n in J if n[0]=='vv' and n[2]==0 and n[3] in (0,1,2,3,7) and n[1]<2]; J=[]
for x,n in J0:
  for ti,(a,b) in enumerate((('u32','u32'),('u16*','u16*'),('void*','void*'),('u32','u16*'))):
    for cq in (0,1):
      y=x.replace('u32 z; void* w; u16 n;','u32 z; %s w; u16 n;'%a).replace('Rec* a; u16* w;','Rec* a; %s w;'%b).replace('w = (u16*)c->w;','w = (%s)c->w;'%b).replace('c->w)','(void*)c->w)')
      if cq: y=y.replace('(P* q, const Cfg* c) {','(P* q, const Cfg* c0) { const Cfg* c = c0;')
      J.append((y,n+(ti,cq)))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(swd.ERR[:1])
open(S+'/bdi.cpp','w').write(J[R[0][2]][0])
print('=====')
b=J0[0]; src=[y for y,n in J if n==('vv',1,0,0,'const Cf&',0,0,0)][0]; J=[]
line=re.search(r'    p->a_ = .*?if \(!p->a_\)',src)[0]
AL=['Cf y; Cf z = y; void* w = (void*)c->w; p->a_ = new (10) Ob(z, w);','Cf y; Cf z = y; p->a_ = new (10) Ob(z, (void*)c->w);','Cf y; Cf z = y; void* w = (void*)c->w; void* m = fn_0002baf8(208, K(10)); if (m) ct(m, &z, w); p->a_ = (Ob*)m;','Cf y; Cf z(y); void* w = (void*)c->w; p->a_ = (Ob*)fn_0002baf8(208, K(10)); if (p->a_) ct(p->a_, &z, w);','Cf y; Cf z = y; void* w = (void*)c->w; Ob* m = new (10) Ob(z, w); p->a_ = m;','Cf y; Ob* m = Ob::mk(y, (void*)c->w); p->a_ = m;']
HE=['p->he()','p->b_ == 0 && p->c_ == 0','!(p->b_ || p->c_)','!p->b_ && !p->c_','q->he()','((const P*)c1)->he()']
ST=['if (p->Pb::init(c) && HE) {','if (p->Pb::init(c)) if (HE) {','if (!p->Pb::init(c)) return 0; if (HE) {','while (p->Pb::init(c) && HE) {','if (!q->Pb::init(c) || !(HE)) return 0; {']
ND=[('int fn_00bde764(P* q, const Cfg* c) {\n  P* p = q;','a'),('int fn_00bde764(P* p, const Cfg* c) {\n','b'),('int fn_00bde764(P* p, const Cfg* c) {\n  Pb* t = p; ','c')]
for ai,al in enumerate(AL):
  for hi,he in enumerate(HE[:5]):
    for si,stt in enumerate(ST):
      for nd,nn_ in ND:
        if nn_!='a' and ('q->' in he): continue
        y=src.replace(line,'    '+al+' if (!p->a_)').replace('if (p->Pb::init(c) && p->he()) {',stt.replace('HE',he)).replace('int fn_00bde764(P* q, const Cfg* c) {\n  P* p = q;',nd)
        if nn_!='a': y=y.replace('q->','p->')
        if nn_=='c': y=y.replace('p->Pb::init','t->Pb::init')
        J.append((y,(ai,hi,si,nn_)))
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(swd.ERR[:1])
open(S+'/bdi.cpp','w').write(J[R[0][2]][0])
