import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
O=['-O2']
a='00a81994'; s=rd('sg_00a81b10').replace('00a81b10',a); i=s.index('void f_%s('%a); H=s[:i]; J=[]
for al in ('(n + 1) * 16','n * 16 + 16','sizeof(V_X[1]) * (n + 1)'):
 for cp in ('b[q] = p[0];','b[q++] = *p;'):
  for lp in ('for (u32 m = n; m; m--) for (u32 i = 0; i < m; i++)','for (u32 m = n; m > 0; m--) for (u32 i = 0; i < m; i++)'):
   J.append((H+('void f_X(void* t, V_X* p, u32 n, V_X* o) { V_X* b = (V_X*)__builtin_alloca(%s); u32 q; for (q = 0; q < n; q++) b[q] = p[q]; %s %s stub_00a81860(t, &b[i], &b[i + 1], &b[i]); *o = b[0]; }\n'%(al,cp,lp)).replace('_X','_'+a),(al,cp,lp)))
sy='_Z10f_%sPvP10V_%sjS1_'%(a,a); R=run(a,sy,J,O); keep(a,sy,'u2',R,J)
a='00b13ec4'; s=rd('sg_00b14080').replace('00b14080',a); i=s.index('struct Nd_%s'%a); H=s[:i]; J=[]
H+='struct Nd_X { void* m_0; void* m_4; u32 m_8; }; struct Da_X; extern "C" { u32 fn_00b21e10(void*, void*, const char*); void fn_00b13ad8(Da_X*, Rd_X*, Nd_X*); void fn_00b13998(Da_X*, Rd_X*, Nd_X*); void fn_00b13c18(Da_X*, Rd_X*, Nd_X*); }\n'
for sw in ('switch (r->v24()) { case 13: A(p, r, n); break; case 14: B(p, r, n); break; case 15: C(p, r, n); break; }','switch (r->v24()) { case 14: B(p, r, n); break; case 15: C(p, r, n); break; case 13: A(p, r, n); break; }','const int k = r->v24(); if (k == 14) B(p, r, n); else if (k == 15) C(p, r, n); else if (k == 13) A(p, r, n);'):
  J.append(((H+'void f_X(Da_X* p, Rd_X* r, Nd_X* n) { n->m_8 = fn_00b21e10(n->m_0, n->m_4, r->v56()); r->v16(); while (r->v12(0)) { %s } r->v20(); }\n'%sw.replace('A(','fn_00b13ad8(').replace('B(','fn_00b13998(').replace('C(','fn_00b13c18(')).replace('_X','_'+a),sw))
sy='_Z10f_%sP11Da_%sP11Rd_%sP11Nd_%s'%((a,)*4); R=run(a,sy,J,O); keep(a,sy,'u2',R,J)
a='010143c8'; J=[]
H='#include "wkc2.h"\nstruct En_X { u16 a, b; }; struct Pt_X { u8 z; };\nstruct Vt_X { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void rl(VT k, void* w); };\nstruct Ls_X { En_X e[8]; u8 y; u8 n; }; struct Hd_X { u8 z[2]; u8 m_2; };\n'
for vt in ('u16','u32','int'):
 for kd in ('const u16 k = l->e[i].b; if (k != 0xffff) v->rl(k, w);','if (l->e[i].b != 0xffff) v->rl(l->e[i].b, w);','const u16 k = l->e[i].b; if (k != INV) v->rl(k, w);','const u16 k = l->e[i].b; if (k != (u16)-1) v->rl(k, w);'):
  for pre in ('','if (l->n) '):
   J.append(((H.replace('struct En','static const u16 INV = 0xffff;\nstruct En',1).replace('VT',vt)+'void f_X(Hd_X* h, Ls_X* l, Vt_X* v, void* w) { %sfor (int i = 0; i < l->n; i++) { %s } l->n = 0; h->m_2 = 0; }\n'%(pre,kd)).replace('_X','_'+a),(vt,kd,pre)))
sy='_Z10f_%sP11Hd_%sP11Ls_%sP11Vt_%sPv'%((a,)*4)
for O in (['-O2'],['-O3'],HF): R=run(a,sy,J,O); keep(a,sy,'u2' if O==['-O2'] else 'o3',R,J)
