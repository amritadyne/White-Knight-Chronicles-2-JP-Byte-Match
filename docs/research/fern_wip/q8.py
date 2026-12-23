import q6; from q6 import *
F.clear()
def lp(cs): return 'r->en(); while (r->nx(0)) { switch (r->kd()) { %s } } r->lv();'%cs
CLS=C['2']
# 00b197f0
EX=nt('void','fn_00b15a14','void*, Rd*, void*')+nt('void','fn_00b149d8','void*, Rd*, void*')+'extern "C" { bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32); }\n'
for i,w in enumerate(('while (fn_00ae4d4c(r, &a, &b, &c)) { switch (a) { case 1: break; default: fn_00ae4e2c(r, c); break; } }','while (fn_00ae4d4c(r, &a, &b, &c)) { if (a != 1) fn_00ae4e2c(r, c); }','while (fn_00ae4d4c(r, &a, &b, &c)) { if (a == 1) continue; fn_00ae4e2c(r, c); }')):
  for j,cs in enumerate(('case 16: fn_00b15a14(t, r, o); break; case 18: fn_00b149d8(t, r, o); break;','case 18: fn_00b149d8(t, r, o); break; case 16: fn_00b15a14(t, r, o); break;')):
   for k,dl in enumerate(('u16 a, b, c;','u16 a; u16 c; u16 b;')):
    F.setdefault('00b197f0',[]).append(('%d%d%d'%(i,j,k),W+P3+RD+'struct T { int x, y; Bf b; };\n'+EX+'void f(void* t, Rd* r, T* o) { o->b.asg(r->st()); { %s %s } %s }\n// as ._Z1fPvP2RdP1T 00b197f0\n'%(dl,w,lp(cs))))
# 00b1a2b0 / 00b19e2c
for x,sl,cal in (('00b1a2b0','v7','fn_00b21160'),('00b19e2c','v8','fn_00b213cc')):
  H='struct Hs { int x, y; Bf b; };\nstruct Fc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual Hs* v7(const void*, u32); virtual Hs* v8(const void*, u32); };\nstruct Cx { Fc* p; }; struct Mx { void* p; };\nextern "C" void %s(void*, Hs*);\n'%cal
  R2=RD.replace('virtual int v10();','virtual u32 v10();').replace('virtual int v17(); };','virtual int v17(); virtual const void* v18(u32); };')
  for i,cs in enumerate(('case 7: { u32 n = r->v10(); o = c->p->%s(r->v18(n), n); break; }'%sl,'case 7: { u32 n = r->v10(); Fc* q = c->p; const void* d = r->v18(n); o = q->%s(d, n); break; }'%sl)):
    for j,nm in enumerate(('o->b.asg(nm.p);','if (nm.p) o->b.asg(nm.p);','o->b.asg(nm.c_()); ')):
      F.setdefault(x,[]).append(('%d%d'%(i,j),W+P3.replace('struct Bf { ','struct Bf { const char* c_() const { return p; } ',1)+R2+H+'void f(Cx* c, Rd* r, Mx* m) { Bf nm(r->st()); Hs* o = 0; %s %s %s(m->p, o); }\n// as ._Z1fP2CxP2RdP2Mx %s\n'%(lp(cs),nm,cal,x)))
      F[x].append(('%d%db'%(i,j),F[x][-1][1].replace('Hs* o = 0; r->en();','r->en(); Hs* o = 0;')))
# 00b1c454
EX=nt('Px*','fn_00b16bcc','void*, Rd*, int')+'extern "C" { void fn_00c6e834(void*, const Op&); void fn_00c6e698(void*, const Op&); }\nstruct Mm { char x[24]; Ar<Op> a; };\n'
for i,cs in enumerate(('case 26: { Px* p = fn_00b16bcc(t, r, 1); if (p && (p->a || p->b)) fn_00c6e834(&o->a, Op((Rx*)p)); break; }','case 26: { Px* p = fn_00b16bcc(t, r, 1); if (p) { if (p->a || p->b) fn_00c6e834(&o->a, Op((Rx*)p)); } break; }')):
  F.setdefault('00b1c454',[]).append((str(i),W+P3+RD+CLS+'struct Px { char x[8]; u32 a; int b_, c_; u32 b; };\n'+EX+'void f(void* t, Rd* r, Mm* m) { Ob* o = new Ob; o->b.asg(r->st()); %s fn_00c6e698(&m->a, Op((Rx*)o)); }\n// as ._Z1fPvP2RdP2Mm 00b1c454\n'%lp(cs)))
if __name__=='__main__': main()
