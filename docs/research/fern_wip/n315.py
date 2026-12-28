import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/w13.cpp').read()
s=s.replace('struct Lc_00bae268 {','@GG\nstruct Lc_00bae268 {').replace(' void cl;','')
s=re.sub(r'struct Lc_00bae268 \{ Fc_00bae268\* p; ~Lc_00bae268\(\) +\{ if \(p != 0\) delete p->dec\(\); \} \};','struct Lc_00bae268 { Fc_00bae268* p; Lc_00bae268(const Lc_00bae268& o) @P : p(o.p) { p->inc(); } ~Lc_00bae268() @Q { if (p != 0) delete p->dec(); } void rel() { delete p->dec(); } @E };',s); assert '@Q' in s
s=s.replace('Fc_00bae268* dec()','void inc() { @K if (r < (u32)-1) ++r; } Fc_00bae268* dec2() { Lk_00bae268 k(0); if (0 < r && r < (u32)-1) --r; Fc_00bae268* t; if (r == 0) t = this; else t = 0; return t; } Lm_00bae268* dec3(); Fc_00bae268* dec()')
s=s.replace('@GG\n','inline Lm_00bae268* Fc_00bae268::dec3() { return (Lm_00bae268*)dec(); }\n')
s=s.replace('struct Fc_00bae268 {','struct Lm_00bae268;\nstruct Fc_00bae268 {',1)
s=s.replace('void* cl;','Fa_00bae268* cl;').replace('struct Ib_00bae268 {','struct Ib_00bae268;\nstruct Fa_00bae268 { Fa_00bae268* nx; int ix; void (*fn)(int, Ib_00bae268&, int); };\nstruct Ib_00bae268 {',1)
s=s.replace('Ia_00bae268& find(int i);','Ia_00bae268& find(int i); Lc_00bae268 imbue(const Lc_00bae268& l); Ib_00bae268& copyfmt(const Ib_00bae268& o); void call(int e) __asm__("fn_00badb28"); void reg(void (*f)(int, Ib_00bae268&, int), int i) __asm__("fn_00badc48"); int& iword(int i) { return find(i).lo; } void*& pword(int i) { return find(i).vp; } void exceptions(int e) { ex = e & 23; clear(st, false); }')
IM='Lc_00bae268 Ib_00bae268::imbue(const Lc_00bae268& l) @X { Lc_00bae268 o(*loc); *loc = l; call(1); return o; }\n'
CF='Ib_00bae268& Ib_00bae268::copyfmt(const Ib_00bae268& o) @X { if (this != &o) { tidy(); *loc = *o.loc; fl = o.fl; pr = o.pr; wi = o.wi; ar = 0; for (Ia_00bae268* p = o.ar; p != 0; p = p->nx) if (p->lo != 0 || p->vp != 0) { iword(p->ix) = p->lo; pword(p->ix) = p->vp; } for (Fa_00bae268* q = o.cl; q != 0; q = q->nx) reg(q->fn, q->ix); call(2); exceptions((int)o.ex); } return *this; }\n'
E=['Lc_00bae268& operator=(const Lc_00bae268& o) @O { %s return *this; }'%b for b in (
'if (p != o.p) { delete p->dec(); p = o.p; p->inc(); }','if (p != o.p) { delete ((Lm_00bae268*)p)->dec(); p = o.p; p->inc(); }','if (p != o.p) { Lm_00bae268* q = (Lm_00bae268*)p; delete q->dec(); p = o.p; p->inc(); }','if (p != o.p) { delete p->dec2(); p = o.p; p->inc(); }','if (p != o.p) { delete p->dec3(); p = o.p; p->inc(); }',
'Lm_00bae268* q = (Lm_00bae268*)p; if (q != o.p) { delete q->dec(); p = o.p; p->inc(); }','Lm_00bae268* q = (Lm_00bae268*)p; if (q != o.p) { delete p->dec(); p = o.p; p->inc(); }')]
Lk=['Lk_00bae268 k(0);','Lk_00bae268 k(0); ']
J=[]
for e in E:
 for q in ('','throw()'):
  for x in ('',):
   for pt in range(2):
    for n in itertools.product(('throw()',),repeat=2):
      t=s.replace('{ Fc_00bae268* p; Lc','{ Lm_00bae268* p; Lc' if pt else '{ Fc_00bae268* p; Lc').replace('@P',n[1]).replace('@Q',q).replace('@E',e.replace('@O',n[0])).replace('@K',Lk[0])+(IM+CF).replace('@X',x)
      if x: t=t.replace('imbue(const Lc_00bae268& l);','imbue(const Lc_00bae268& l) throw();').replace('copyfmt(const Ib_00bae268& o);','copyfmt(const Ib_00bae268& o) throw();')
      J.append((t,(E.index(e),pt,q[:1],x[:1],n[0][:1],n[1][:1])))
for a,y,f in (('00badd5c','_ZN11Ib_00bae2685imbueERK11Lc_00bae268','w14'),('00baedd4','_ZN11Ib_00bae2687copyfmtERKS_','w15')):
  R=run(a,y,J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:14])
  open(S+'/%s.cpp'%f,'w').write(J[R[0][2]][0])
