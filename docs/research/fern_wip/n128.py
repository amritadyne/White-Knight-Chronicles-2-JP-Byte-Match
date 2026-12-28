import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
x=open(S+'/gm/u2_00c467c4.cpp').read(); print(run('00c46898','_ZN10C_00c467c4D1Ev',[(x,0)],['-O2']))
a='00c8e940'; J=[]
for o in ('Rf* o = tls;','Rf*& r = tls; Rf* o = r;'):
  for d in ('if (o && --o->m_8 == 0) o->v5();','if (o) { if (--o->m_8 == 0) o->v5(); }'):
    for v in ('virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5();',):
      for w in ('tls = p;','r = p;'):
        if w[0]=='r' and 'r =' not in o: continue
        J.append(('#include "wkc2.h"\nstruct Rf { %s u32 z; int m_8; }; extern __thread Rf* tls_00c8e940;\n#define tls tls_00c8e940\nvoid f_00c8e940(Rf* p) { if (p) p->m_8++; %s %s %s }\n'%(v,o,d,w),(o,d,w)))
sy='_Z10f_00c8e940P2Rf'; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00c87c1c'; s=rd('hk3_00c87d00').replace('00c87d00',a).replace('extern "C" { int','extern "C" { int fn_00bc8710(const char*); int',1); i=s.index('St_%s f_%s'%(a,a)); J=[]
for b in ('const int m = fn_00bc8710(b); const int l = a.n - 1; char* p = (char*)TM->allocateChunk(l + m + 1, 23); mc(p, a.d, l); mc(p + l, b, m + 1); return St_X(p, l + m + 1, l + m + 1);','const int l = a.n - 1; const int m = fn_00bc8710(b); char* p = (char*)TM->allocateChunk(l + m + 1, 23); mc(p, a.d, l); mc(p + l, b, m + 1); return St_X(p, l + m + 1, l + m + 1);','const int m = fn_00bc8710(b); const int l = a.n; char* p = (char*)TM->allocateChunk(l + m, 23); mc(p, a.d, l - 1); mc(p + l - 1, b, m + 1); return St_X(p, l + m, l + m);','const int n = fn_00bc8710(b) + a.n; const int l = a.n - 1; char* p = (char*)TM->allocateChunk(n, 23); mc(p, a.d, l); mc(p + l, b, n - l); return St_X(p, n, n);','const int m = fn_00bc8710(b); const int n = m + a.n; const int l = a.n - 1; char* p = (char*)TM->allocateChunk(n, 23); mc(p, a.d, l); mc(p + l, b, m + 1); return St_X(p, n, n);'):
  J.append((s[:i]+'St_%s f_%s(const St_%s& a, const char* b) { %s }\n'%(a,a,a,b.replace('X',a)),b))
sy='_Z10f_%sRK11St_%sPKc'%(a,a); R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00fe1840'; s=rd('hk3_00fdf104').replace('00fdf104',a); i=s.index('extern "C" { void fn_00fdf988'); 
F='extern "C" { void fn_00fe1910(); void fn_00fe166c(); void fn_00fe2568(); void fn_00fe3e58(); void fn_00fe4888(); void fn_00fe3908(); void fn_00fe1e20(); void fn_00fe1f34(); void fn_00fe2840(); void fn_00fe29ec(); extern const u32 lbl_0129c460[]; } typedef void (*Fp)(); extern Fp g_t[8] __asm__("lbl_0157f430"); struct Hs_X { Fp* p; int n; Fp a, b; }; extern "C" void fn_01057794(void* q, int k, Hs_X h); extern "C" void fn_010577a4(void* q, int k, const u32* t);\n'
T={7:'2568',0:'3e58',1:'4888',2:'3908',3:'1e20',4:'1f34',5:'2840',6:'29ec'}; J=[]
for o in ([7,0,1,2,3,4,5,6],[0,1,2,3,4,5,6,7],[4,5,6,7,0,1,2,3],[6,7,0,1,2,3,4,5],[3,4,5,6,7,0,1,2],[5,6,7,0,1,2,3,4],[2,3,4,5,6,7,0,1],[1,2,3,4,5,6,7,0],[4,5,0,1,2,3,6,7],[4,5,0,1,2,6,3,7],[4,6,0,1,2,3,5,7],[4,5,6,0,1,2,3,7]):
  J.append(((s[:i]+F+'void f_X(void* q) { Hs_X h; h.a = fn_00fe166c; h.b = fn_00fe1910; h.p = g_t; h.n = 8; %s fn_01057794(q, 3, h); fn_010577a4(q, 3, lbl_0129c460); }\n'%' '.join('g_t[%d] = fn_00fe%s;'%(k,T[k]) for k in o)).replace('X',a),o))
sy='_Z10f_%sPv'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00cda9b8'; J=[]
V=lambda n:' '.join('virtual int v%d();'%k for k in range(n))
for r in ('bool','hkBool'):
 for b in ('t->v13(); const void* k = t->v7(); return t->m_24->w7(k, b) == 0;','t->v13(); return t->m_24->w7(t->v7(), b) == 0;','t->v13(); return !t->m_24->w7(t->v7(), b);'):
  for nv in range(4):
    x='#include "wkc2.h"\nstruct hkBool { char m_bool; hkBool(bool b) : m_bool(b) {} };\nstruct W { virtual int w0(); virtual int w1(); virtual int w2(); virtual int w3(); virtual int w4(); virtual int w5(); virtual int w6(); virtual int w7(const void*, const void*); }; struct T { %s virtual const void* v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual void v13(); u32 z[5]; W* m_24; };\n%s f_00cda9b8(T* t, const void* b) { %s }\n'%(V(7),r,b)
    if nv==1: x=x.replace('W* m_24','const void* cl() { v13(); return v7(); } W* m_24').replace('t->v13(); return t','return t').replace('t->v13(); return !t','return !t').replace('t->v7()','t->cl()')
    if nv==2: x=x.replace('virtual int w7','virtual bool w7').replace(' == 0','')
    if nv==3: x=x.replace('virtual int w7','virtual hkBool w7').replace(' == 0','.m_bool == 0').replace('return !','return ').replace(', b);',', b).m_bool == 0;')
    J.append((x,(r,b,nv)))
sy='_Z10f_00cda9b8P1TPKv'; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
