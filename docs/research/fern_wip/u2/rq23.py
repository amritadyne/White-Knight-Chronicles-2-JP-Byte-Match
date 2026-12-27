import os,itertools
S=os.environ['S']
from rp1 import *
V=[]
H='''#include "wkc2.h"
struct S; extern "C" { S& fn_00c61740(S&, const char*); S& fn_00c6b7a8(S&); S& fn_00c6c998(S&, LT); }
extern S cout_; extern const char s1[], s2[], s3[], s4[], s5[];
extern "C" { static __attribute__((noinline)) void stub_00b10a20(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); }
static __attribute__((noinline)) void stub_00b0fb68(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); }
static __attribute__((noinline)) void stub_00b0f3a0(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); } }
static inline void ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) fn_00c61740(cout_, s2); }
struct Op { void* p; }; struct Ar { u32 cap, n; Op* d; };
struct It { Op* p; It(Op* q) : p(q) {} bool operator!=(const It& o) const { return p != o.p; } void operator++() { ++p; } Op& operator*() const { return *p; } };
struct Br : Ar { It bg() { return It(d); } It en() { return It(d + n); } };
struct T { int z[3]; const char* nm; int v; int y; char m[104]; char k[32]; Br a; };
'''.replace('LT','int')
for sg in ('T* t','const T* t_c','volatile T* t_c'):
 for lp in ('Op* e = t->a.d + t->a.n; for (Op* i = t->a.d; i != e; ++i) if (i->p) stub_00b0f3a0(i->p, n);','Br& a = t->a; It e = a.en(); for (It i = a.bg(); i != e; ++i) if ((*i).p) stub_00b0f3a0((*i).p, n);','Br& a = t->a; It i = a.bg(), e = a.en(); for (; i != e; ++i) { void* p = (*i).p; if (p) stub_00b0f3a0(p, n); }','Br& a = t->a; Op* i = a.d; Op* e = i + a.n; for (; i != e; ++i) { void* p = i->p; if (p) stub_00b0f3a0(p, n); }'):
  for t1 in ('T* q = (T*)t;',''):
   b='T* t = (T*)t_c; ' if '_c' in sg else ''
   b+='ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); n++; ind(n); fn_00c6b7a8(fn_00c6c998(fn_00c61740(cout_, s4), t->v)); stub_00b10a20(t->m, n); stub_00b0fb68(t->k, n); '+lp+' n--; ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5));'
   if not t1: V.append(H+'extern "C" void fn(%s, int n) { %s }\n// as .fn 00b112d0\n'%(sg,b))
   else: V.append(H+'extern "C" void fn(%s, int n) { %s }\n// as .fn 00b112d0\n'%(sg,b.replace('stub_00b10a20(t->m','stub_00b10a20(((T*)t_c)->m').replace('stub_00b0fb68(t->k','stub_00b0fb68(((T*)t_c)->k').replace('Br& a = t->a','Br& a = ((T*)t_c)->a').replace('t_c','t' if '_c' not in sg else 't_c')))
go('00b112d0',V)
