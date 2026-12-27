from rp1 import *
import itertools
s=open(S+'/u2/last_00b2aba4.cpp').read(); a='void f('; H=s[:s.index(a)]; V=[]
for o in itertools.permutations(('t->m_782 = 0;','t->gen = 0;','t->m_768 = 0;','*h = 0;')):
  for d,ht in (('','u32* h'),('struct Hh { u32 v; Hh& operator=(u32 x) { v = x; return *this; } operator u32() const { return v; } };\n','Hh* h'),('union Hh { u32 v; struct { u16 a, b; } s; Hh& operator=(u32 x) { v = x; return *this; } operator u32() const { return v; } };\n','Hh* h'),('','void** h'),('','volatile u32* h'),('','int* h')):
   for m in (0,1):
    g='u32 i = p->fi(*h);' if 'void' not in ht else 'u32 i = p->fi((u32)*h);'
    v=H+d+'void f(Pl** pp, %s) { Pl* p = *pp; %s Tt* t = &p->at(i); %s }\n// as ._Z1fPP2Pl%s 00b2aba4\n'%(ht,g,' '.join(o),{'u32* h':'Pj','Hh* h':'P2Hh','void** h':'PPv','volatile u32* h':'PVj','int* h':'Pi'}[ht])
    if m: v=v.replace('u32 m_768;','void* m_768;')
    V.append(v)
import bat
r,D=bat.score('00b2aba4',V,fl=['-O3']); i=r.index(min(r)); print(sorted(r)[:9]); bat.show('00b2aba4',D[i],400); print(V[i][-330:])
if min(r)==0: open(S+'/gm/o3_00b2aba4.cpp','w').write(V[i])
s=open(S+'/u2/last_00aebf1c.cpp').read(); H=s[:s.index('void f(')]; V=[]
for r in ('t->mv(o);','Ar<Op>& a = t->a; o->rsv(a.n); LP a.clr();','T* t2 = t; Ar<Op>& a = t->a; o->rsv(a.n); LP a.clr();'):
 for l in ('Ar<Op>::It e = a.en(); for (Ar<Op>::It i = a.bg(); i != e; ++i) { (*i).p->set(0); fn_00c5fde8(o, &*i); }','Ar<Op>::It i = a.bg(); Ar<Op>::It e = a.en(); for (; i != e; ++i) { (*i).p->set(0); fn_00c5fde8(o, &*i); }','Ar<Op>::It i = a.bg(), e = a.en(); while (i != e) { Op& q = *i; ++i; q.p->set(0); fn_00c5fde8(o, &q); }'):
  for sg in ('T* t, Ar<Op>* o','T* t, volatile Ar<Op>* o_c','T* t, const Ar<Op>* o_c'):
   for ob in ('if (t->o) t->o->v2(t);','T* w = (T*)t; if (w->o) w->o->v2(t);'):
    b='%s%s %s'%('Ar<Op>* o = (Ar<Op>*)o_c; ' if '_c' in sg else '',r.replace('LP',l),ob)
    h=H
    if 'mv' in r: h=H.replace('Ar<Op> a; };','Ar<Op> a; void mv(Ar<Op>* o); };')+'inline void T::mv(Ar<Op>* o) { o->rsv(a.n); %s a.clr(); }\n'%l
    V.append(h+'void f(%s) { %s }\n// as ._Z1fP1TP%s2ArI2OpE 00aebf1c\n'%(sg,b,'V' if 'vol' in sg else 'K' if 'const' in sg else ''))
go('00aebf1c',V)
