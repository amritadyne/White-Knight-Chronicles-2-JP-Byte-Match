from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
for i,l in enumerate(['for (u64 i = 0; i < 40; i++) a[i].set(b[i]);','for (u64 i = 0; i < 40; i++) stub_00593cd8(a + i, b + i);','for (u64 i = 0; i < 40; i++) stub_00593cd8(a[i], b[i]);','for (u64 i = 0; i < 40; i++) stub_00593cd8(s->t[i], q->t[i]);','for (u64 i = 0; i < 40; i++) s->t[i].set(q->t[i]);']):
  for v in ('void','T*'):
    t=W+E+'struct T { u32 w[11]; inline void set(const T& o); };\nstruct S { T t[40]; };\nstatic __attribute__((noinline)) '+v+' stub_00593cd8(T'+('& a, const T&' if i in (2,3) else '* a, const T*')+' b) { __asm__ volatile ("" : : "r"(&a), "r"(&b)); '+('return 0; ' if v!='void' else '')+'}\ninline void T::set(const T& o) { stub_00593cd8('+('*this, o' if i in(2,3) else 'this, &o')+'); }\nvoid fn_00595550('+('S* s, const S* q' if 's->' in l else 'T* a, const T* b')+') { '+l+' }\n}\n'
    T[str(i)+v]=t
sv(0x595550,T,3)
T={}
L=['stub_00039ff0','stub_0003a048','stub_0003a094','stub_0003a0e8','stub_0003a12c','stub_0003a14c','stub_0003a1a8']
for rt,ct in itertools.product(('u8','bool','int'),('u8','int')):
 for ob in ('struct K { u8 v; };','struct K { u8 v; inline K() {} };','struct K { u8 v; inline K(int i); };'):
  for lv in ('default: break;',''):
   if 'int i' in ob: dec='K c(a->k); K d(5);'; 
   else: dec='K c; K d; stub_0003a028(&c, a->k); stub_0003a124(&d, 5);'
   st='static __attribute__((noinline)) void stub_0003a028(K* k, u8 v) { __asm__ volatile ("" : : "r"(k), "r"(v)); }\nstatic __attribute__((noinline)) void stub_0003a124(K* k, int v) { __asm__ volatile ("" : : "r"(k), "r"(v)); }\nstatic __attribute__((noinline)) '+rt+' stub_0003ac68(const K* k, const K* q) { '+rt+' r; __asm__ volatile ("" : "=r"(r) : "r"(k), "r"(q)); return r; }\n'+''.join(f'static __attribute__((noinline)) void {n}(A* a, void* b) {{ __asm__ volatile ("" : : "r"(a), "r"(b)); }}\n' for n in L)
   sw='switch (('+ct+')stub_0003ac68(&c, &d)) { '+' '.join(f'case {i}: {n}(a, b); break;' for i,n in enumerate(L))+' '+lv+' }'
   if 'int i' in ob: st=st.replace('stub_0003a124(','stub_0003a124(',1)+'inline K::K(int i) { stub_0003a124(this, i); }\n'; dec='K c; stub_0003a028(&c, a->k); K d(5);'; ob=ob.replace('inline K(','inline K() {} inline K(')
   T[rt+ct+ob[17:26]+str(len(ob))+lv[:2]]=W+E+ob+'\nstruct A { u8 k; };\n'+st+'void fn_0003aee0(A* a, void* b) { '+dec+' '+sw+' }\n}\n'
sv(0x3aee0,T,4)
