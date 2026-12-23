import w2; from w2 import *
import t6
F.clear()
from t1 import VQ
MZ='struct D1 { char x[12]; const char* nm; }; struct D2 { char x[24]; D1** v; }; struct Mz { char x[28]; D2* d; };\n'
ext=nt('void','fn_00b19ab0','void*, Rd*, Mz*, void*')+'extern "C" { void fn_00b0bad0(Mz*, void*); }\n'
for lv in (0,1):
 for zi,zf in enumerate(('a.z2(); b.z2();','b.z2(); a.z2();')):
  for ti,tc in enumerate(('Vx p, q; p.st(v[0], v[1], v[2]); q.st(v[3], v[4], v[5]); o->bd.a = p; o->bd.b = q;','Vx p; Vx q; q.st(v[3], v[4], v[5]); p.st(v[0], v[1], v[2]); o->bd.a = p; o->bd.b = q;','Bd2 w; w.a.st(v[0], v[1], v[2]); w.b.st(v[3], v[4], v[5]); *(Bd2*)&o->bd = w;')):
   for f in 'wf':
    for ini in (0,1):
     vx=VQ.replace('struct Vx { Qd q; ','struct Vx { union { Qd q; float f[4]; }; void st(float x, float y, float z) { f[0] = x; f[1] = y; f[2] = z; } ')
     cl='struct Bd { Vx a, b; Bd() { %s } };\nstruct Bd2 { Vx a, b; };\n'%zf
     cl+='struct B0 : stub_C { B0() {} virtual ~B0(); };\n' if lv else ''
     cl+='struct Ob : %s { Bf b; u32 f16; Ar<int> a20; Bd bd; %s virtual ~Ob(); %s };\n'%('B0' if lv else 'stub_C','Ob(u32 i) : f16(i) {}' if ini else 'Ob() {}',NW)
     A_('00b1b0e4','%d%d%d%s%d'%(lv,zi,ti,f,ini),W+P4+vx+RR+EX+cl+MZ+ext+'void f(void* t, Rd* r, Mz* m, u32 i) { Ob* o = new Ob%s; %s o->b.asg(m->d->v[i]->nm); fn_00b0bad0(m, o); u16 k, b, x; float v[6]; %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 5: fn_00b19ab0(t, r, m, o); break; } } r->lv(); }\n// as ._Z1fPvP2RdP2Mzj 00b1b0e4\n'%('(i)' if ini else '','' if ini else 'o->f16 = i;',lpx(f,'switch (k) { case 2: if (fn_00ae5020(r, v, 6, x, b)) { %s } break; %s }'%(tc,df)).replace('&k, &x, &b','&k, &x, &b')))
if __name__=='__main__': main()
