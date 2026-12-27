#include "wkc2.h"
struct S; extern "C" { S& fn_00c61740(S&, const char*); S& fn_00c6b7a8(S&); S& fn_00c6c998(S&, u32); }
extern S cout_; extern const char s1[], s2[], s3[], s4[], s5[];
extern "C" { static __attribute__((noinline)) void stub_00b10a20(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); }
static __attribute__((noinline)) void stub_00b0fb68(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); }
static __attribute__((noinline)) void stub_00b0f3a0(void* p, u64 n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); } }
static inline void ind(int n) { if (n <= 64) for (int i = 0; i < n; i++) fn_00c61740(cout_, s2); }
struct Op { void* p; }; struct Ar { u32 cap, n; Op* d; };
struct It { Op* p; It(Op* q) : p(q) {} bool operator!=(const It& o) const { return p != o.p; } bool operator==(const It& o) const { return p == o.p; } void operator++() { ++p; } Op& operator*() const { return *p; } };
struct Rp { Op* p; Rp(Op* q) : p(q) {} operator bool() const { return p->p != 0; } }; struct Cf { u64 n; Cf(int k) : n(k) {} void operator()(const Op& o) const { if (o.p) stub_00b0f3a0(o.p, n); } };
template <class I, class F> static inline void each(I b, I e, F f) { for (; b != e; ++b) f(*b); }
template <class I> static inline void ea2(I b, I e, int n) { for (; b != e; ++b) if (b->p) stub_00b0f3a0(b->p, n); }
static inline void lf(const Op& o, int n) { if (o.p) stub_00b0f3a0(o.p, n); }
static inline void lg(void* p, int n) { if (p) stub_00b0f3a0(p, n); }
static inline void lh(void* p, int n) { if (!p) return; stub_00b0f3a0(p, n); }
struct Br : Ar { void al(int n) { for (Op* i = d; i != d + this->Ar::n; ++i) lg(i->p, n); } void am(int k) { Op* e = d + n; for (Op* i = d; i != e; ++i) lh(i->p, k); } It bg() { return It(d); } It en() { return It(d + n); } };
struct T { int z[3]; const char* nm; int v; int y; char m[104]; char k[32]; Br a; };
extern "C" void fn(T* t, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); n++; ind(n); fn_00c6b7a8(fn_00c6c998(fn_00c61740(cout_, s4), t->v)); stub_00b10a20(((T*)t)->m, n); stub_00b0fb68(((T*)t)->k, n); Br& a = ((T*)t)->a; each(a.d, a.d + a.n, Cf(n)); n--; ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5)); }
// as .fn 00b112d0
