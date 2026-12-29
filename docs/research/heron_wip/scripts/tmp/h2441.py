exec(open('/tmp/claude-0/mv.py').read())
import itertools
def U(a):
  t=open(f'build/heron/uk/{a}.cpp').read(); t=t[t.index('#include "wkc2.h"')+17:]; return t.replace('#include "wkc2.h"','')
def R(t,*p):
  for a,b in p:
    assert a in t,a
    t=t.replace(a,b)
  return t
if k=='0':
  t=U('000e6a90')
  t=R(t,('struct S { void* p; };','struct S;'),('int fn_000e6a90(','int fn_@A('),('!stub_000e66c8((u32)s)','!s->a()'),('!stub_000e6680((u32)s)','!s->b()'),('stub_000e6760((u32)s, &a)','s->c(&a)'),('stub_000e6710((u32)s, &b)','s->d(&b)'),('extern "C" {\nint','struct S { @@p p; bool a() { return stub_000e66c8((u32)this); } bool b() { return stub_000e6680((u32)this); } void c(int* x) { stub_000e6760((u32)this, x); } void d(int* x) { stub_000e6710((u32)this, x); } };\nextern "C" {\nint'),('(S* s)','(@@S s)'))
  W('000e6a90',t,alts=[('@@p',['void*','u32']),('@@S',['S*','u32'])]+([] if 1 else []),flags='-O2 -fexceptions',mx=99)
if k=='1':
  t=U('000e3f4c'); i=t.index('s->a24 = t->n;'); j=t.index('return 0; } }')
  st=['s->a24 = t->n; s->a20 = t;','s->a44 = (ZE0_)(-1);','s->a56 = 0;','s->b68 = 0;','s->a48 = 0; s->a52 = 0;','s->b28 = 0; s->b80 = 0;']
  t=t[:i]+'@@x '+t[j:]
  W('000e3f4c',t,alts=[('@@x',[' '.join(p) for p in itertools.permutations(st)])],flags='-O2',mx=999)
if k=='2':
  t=U('000e5f88'); i=t.index('s->b110 = 0;'); j=t.index('r = stub_000e3d1c')
  st=['s->b110 = 0;','s->b32 = 1;','s->b116 = 1;','s->k112 = 0;','s->b109 = 1;','s->k16 = -5;','s->b108 = 0;']
  t=t[:i]+'@@x '+t[j:]
  import random
  P=[' '.join(p) for p in itertools.permutations(st)]; random.seed(3); random.shuffle(P)
  W('000e5f88',t,alts=[('@@x',P[int(sys.argv[2]):int(sys.argv[2])+1300])],flags='-O2',mx=2000)
if k=='3':
  t=U('000ed528')
  t=R(t,('void fn_000e956c(void*, int); void fn_000e9538(void*);','void fn_000e956c(u32, int); void fn_000e9538(u32);'),('void* k116; };','void* k116; void lk(); void ul(); }; '),('struct Rz {','inline void S::lk() { fn_000e956c((u32)this, 0); } inline void S::ul() { fn_000e9538((u32)this); }\nstruct Rz {'),('fn_000e956c(s, 0);','s->lk();'),('fn_000e9538(s);','s->ul();'),
   ('u32 v = (u32)z; if (z) v = ((u32*)z)[2]; s->k104 = v;','@@z'),('if (s->k104) {','@@T'))
  i=t.index('@@T'); t=t[:i]+'@@T'
  T="{ void* gg = g_01550c20; Rz r(s->k116); fn_00bc4790(gg, r.p); }"
  W('000ed528',t,alts=[('@@z',['if (z) s->k104 = ((u32*)z)[2]; else s->k104 = (u32)z;','if (z) s->k104 = ((u32*)z)[2]; else s->k104 = 0;','s->k104 = z ? ((u32*)z)[2] : (u32)z;','s->k104 = z ? ((u32*)z)[2] : 0;']),
  ('@@T',['if (s->k104) { s->ul(); if (s->k116) '+T+' else fn_00bc3740((void*)s->k104); } else s->ul(); }','if (!s->k104) { s->ul(); return; } s->ul(); if (s->k116) '+T+' else fn_00bc3740((void*)s->k104); }','if (s->k104) { s->ul(); if (s->k116) { '+T+' return; } fn_00bc3740((void*)s->k104); return; } s->ul(); }'])],flags='-O2 -fexceptions',mx=99)
if k=='4':
  P=''' 
extern "C" int fn_@A(@@S s) { if (!(stub_000e6a48(s->p) & 1)) return 0; if (!(stub_000e6a00(s->p) & 1)) return 0; if (!@@a) return 0; if (!@@b) return 0; int a, b; @@c; @@d; float d = (float)(a - b); if (d >= -8688.39941f && d <= 8688.39941f) return 0; if (d > 8688.39941f) return 1; return 2; }'''
  t=U('000e6a90'); hd=t[t.index('extern "C"'):t.index('extern "C" {\nint')]
  for q in ('u32','u64','s64','void*','int'):
    h=R(hd,('stub_000e66c8(u32','stub_000e66c8(@@q'),('stub_000e6680(u32','stub_000e6680(@@q'),('stub_000e6760(u32','stub_000e6760(@@q'),('stub_000e6710(u32','stub_000e6710(@@q')).replace('@@q',q)
    print(q); W('000e6a90',h+P,alts=[('@@p',['void*']),('@@S',['S*','const S*']),('@@a',['stub_000e66c8((%s)s)'%q,'stub_000e66c8((%s)(u32)s)'%q,'stub_000e66c8((%s)&s->p)'%q]),('@@b',['stub_000e6680((%s)s)'%q,'stub_000e6680((%s)(u32)s)'%q,'stub_000e6680((%s)&s->p)'%q]),('@@c',['stub_000e6760((%s)s, &a)'%q,'stub_000e6760((%s)(u32)s, &a)'%q]),('@@d',['stub_000e6710((%s)s, &b)'%q,'stub_000e6710((%s)(u32)s, &b)'%q])],flags='-O2',mx=99,show=6)
