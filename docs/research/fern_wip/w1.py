import v7,itertools; from v7 import *
F.clear()
H='struct Tt { int x; bool f4; float f8; };\nstruct stub_G { int c[2]; int f8, f12, f16; float f20, f24, f28, f32; int f36, f40; float f44; int f48; Bf b; stub_G(); ~stub_G(); %s };\n'%NW
c={'a':'case 20: { float v[4]; if (fn_00ae5020(r, v, 4, x, b)) { o->f20 = v[0]; o->f24 = v[1]; o->f28 = v[2]; o->f32 = v[3]; } break; }',
'b':'case 21: { int v[2]; if (fn_00ae4ec4(r, v, 2, x, b)) { o->f36 = v[0]; o->f40 = v[1]; } break; }',
'c':'case 22: { float v; if (fn_00ae5020(r, &v, 1, x, b)) o->f44 = v; break; }',
'd':'case 23: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) o->f48 = v; break; }'}
df='default: fn_00ae4e2c(r, b); break;'
N1='fn_00ae4d4c(r, &k, &x, &b)'
def lpx(f,body): return ('while (%s) { %s }'%(N1,body)) if f=='w' else 'for (bool m = %s; m; m = %s) { %s }'%(N1,N1,body)
for l1 in 'wf':
 for l2 in 'wf':
  for od in ('abcd','cdba','bacd'):
   for top in (0,1):
    d='u16 k, x, b;'
    A_('00b18304',l1+l2+od+str(top),W+P4+RR+EX+H+'stub_G* f(Tt* t, Rd* r) { stub_G* o = new stub_G; if (t->f4) o->f44 = t->f8; %s %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 8: { o->b.asg(r->st()); %s %s break; } } } r->lv(); return o; }\n// as ._Z1fP2TtP2Rd 00b18304\n'%(d if top else '{ '+d,lpx(l1,'switch (k) { case 19: { int v[3]; if (fn_00ae4ec4(r, v, 3, x, b)) { o->f8 = v[0]; o->f12 = v[1]; o->f16 = v[2]; } break; } %s }'%df)+('' if top else ' }'),'' if top else d,lpx(l2,'switch (k) { %s %s }'%(' '.join(c[q] for q in od),df))))
if __name__=='__main__': main()
