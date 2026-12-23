import s4; from s4 import *
b=dict(F['00b1c7b4'])['0']; sv={k:list(v) for k,v in F.items()}; F.clear()
e='o->f36 = fn_00b2e154() - t0;'; q='u32 t0 = fn_00b2e154(); '
V={'a':('', 'u32 t1 = fn_00b2e154(); o->f36 = t1 - t0;'),'b':('','u32 dt = fn_00b2e154() - t0; o->f36 = dt;'),'c':('','{ u32 t1 = fn_00b2e154(); u32 dt = t1 - t0; o->f36 = dt; }'),'d':('st','o->st(fn_00b2e154() - t0);'),
'f':('p','*(&o->f36) = fn_00b2e154() - t0;'),'g':('','*(u32*)((char*)o + 36) = fn_00b2e154() - t0;')}
for k,(m,v) in V.items():
  t=b.replace(e,v)
  if m=='st': t=t.replace('u32 f36;','u32 f36; void st(u32 v) { f36 = v; }')
  F.setdefault('00b1c7b4',[]).append((k,t))
# attribute setters / result handling
t=b.replace('o->f16 = v;','o->s16(v);').replace('o->f20 = v;','o->s20(v);').replace('u32 f36;','u32 f36; void s16(u32 v) { f16 = v; } void s20(u32 v) { f20 = v; }'); F['00b1c7b4'].append(('s',t))
F['00b1c7b4'].append(('v',b.replace(q,'').replace('stub_G* o = new','u32 t0; t0 = fn_00b2e154(); stub_G* o = new')))
F['00b1c7b4'].append(('w',b.replace('u32 fn_00b2e154();','int fn_00b2e154();')))
F['00b1c7b4'].append(('x',b.replace('u32 fn_00b2e154();','long fn_00b2e154();')))
F['00b1c7b4'].append(('y',b.replace('u32 f36;','int f36;').replace('u32 fn_00b2e154();','int fn_00b2e154();').replace('u32 t0','int t0')))
F['00b1c7b4'].append(('z',b.replace('u32 f36;','float f36;') if 0 else b.replace('r->en(); ','Rd* r0 = r; r->en(); ',1)))
# b15a14
H='struct Fc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual Rx* v6(const void*, u32, u32, const u32*); };\nstruct T { Fc* fc; int y[3]; u32 f16; };\nstruct D { u32 a, c, b; Op o, o2; D() : a(0), c(0), b(0) {} };\nstruct O { char x[64]; int l; };\n'+nt('void','fn_00b150c8','void*, O*, D*, const void*')+'extern "C" { void fn_00c6f218(void*, const D&); }\n'
R=RD.replace('virtual int v10();','virtual u32 v10();').replace('virtual int v16();','virtual int v16(void*, int);').replace('virtual int v17(); };','virtual int v17(); virtual const void* v18(u32); };')
assert R!=RD and 'v18' in R
for i,rd in enumerate(('u16 a, b; u32 c; r->v16(&a, 2); r->v16(&b, 2); r->v16(&c, 4);',)):
 for j,cd in enumerate(('c && (u16)(b - 1) <= 1','c != 0 && (b == 1 || b == 2)','c && b >= 1 && b <= 2')):
  for k,md in enumerate(('const void* p; if (r->nx(0) && r->kd() == 17) { IN } else p = 0;','const void* p = 0; if (r->nx(0) && r->kd() == 17) { IN }','const void* p = 0; if (r->nx(0)) { if (r->kd() == 17) { IN } }')):
   for l,inn in enumerate(('u32 n = r->v10(); p = r->v18(n); d.o = Op(t->fc->v6(p, n, d.b, &z));','u32 n = r->v10(); p = r->v18(n); { Op q(t->fc->v6(p, n, d.b, &z)); d.o = q; }')):
    F.setdefault('00b15a14',[]).append(('%d%d%d%d'%(i,j,k,l),W+P4+R+H+'void f(T* t, Rd* r, O* o) { D d; %s if (%s) { u32 z = t->f16; d.a = a; d.b = b; d.c = c; r->en(); %s fn_00b150c8(t, o, &d, p); r->lv(); fn_00c6f218(&o->l, d); } }\n// as ._Z1fP1TP2RdP1O 00b15a14\n'%(rd,cd,md.replace('IN',inn))))
if __name__=='__main__': main()
