import sys
from rj import *
go('00ace5c0','''struct Bf { char s[256]; }; struct Ov { int pr; u32 tp; void* a; void* b; u16 l1, l2; Bf p1; Bf p2; }; struct Ov_tw : Ov {};
struct AR { u8 z[2140]; @{ot} off; u32 z1; u32 n; Ov* g1(u32 i) { return n > i ? (Ov*)((u32)off + i * 532) : 0; } Ov* g2(u32 i) { u32 o = 0; if (n > i) o = i * 532; return (Ov*)((u32)off + o); } Ov& g3(u32 i) { if (i >= n) return ((Ov*)off)[0]; return ((Ov*)off)[i]; } };
struct T { u8 z[152]; u64 lk[3]; AR ar; }; struct T_tw : T {};
extern "C" { void fn_00adeb80(void*); void fn_00adead4(void*); void* fn_00bc80a0(void*, int, u32); u32 fn_00bc8710(const char*) __attribute__((@{pu})); @{n8} fn_00ac85a8(const char*, Bf*);
static __attribute__((noinline)) @{rb} fn_00acaf50(u32 a) { @{rb} r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; }
static __attribute__((noinline)) int fn_00acaedc(T* a, int b) { int r; __asm__("" : "=r"(r) : "r"(a), "r"(b)); stub_any(); return r; }
static __attribute__((noinline)) void fn_00accbb4(T* a, int b) { __asm__ volatile("" : : "r"(a), "r"(b) : "memory"); stub_any(); } }
static inline void sl(char* s, u16& n) { while (n != 0 && s[n - 1] == 47) { n--; s[n] = 0; } }
static inline void sl2(char* s, u16* n) { while (*n && s[*n - 1] == 47) s[--*n] = 0; }
static inline void sl3(char* s, u16& n) { while (n > 0 && s[n - 1] == 47) { --n; s[n] = 0; } }
''','''int f(T* t, int pr, const char* p1, void* a, void* b, const char* p2, u32 tp) { @{G} int e = 0x80010706; fn_00adeb80(t->lk); int i = fn_00acaedc(t, pr); if (@{I}) { @{A} Ov* v = @{g}; fn_00bc80a0(v, 0, 532); v->pr = pr; fn_00ac85a8(p1, &v->p1); fn_00ac85a8(p2, &v->p2); @{L} @{M} @{S} fn_00accbb4(t, 0); e = 0; } fn_00adead4(t->lk); return e; }''',dict(
 pu=["pure","nothrow, pure","const"],ot=['u32','Ov*','char*'],rb=['bool','u8'],n8=['bool'],g=['t->ar.g1(i)','t->ar.g2(i)','&t->ar.g3(i)','r.g1(i)','r.g2(i)','&r.g3(i)'],A=['AR& r = t->ar;'],
 G=['if (unlikely(!fn_00acaf50(tp))) return 0x80010707; if (unlikely(@{ab})) return 0x80010707;','if (unlikely(!fn_00acaf50(tp)) || unlikely(@{ab})) return 0x80010707;','if (unlikely(!fn_00acaf50(tp))) return 0x80010707; if (a != 0 && unlikely(b != 0)) return 0x80010707;'],ab=['a != 0 && b != 0','a && b'],
 I=['i >= 0','likely(i >= 0)','!unlikely(i < 0)'],L=['v->l1 = fn_00bc8710(v->p1.s); v->l2 = fn_00bc8710(v->p2.s);'],
 M=['v->a = a; v->b = b; v->tp = tp;','v->tp = tp; v->a = a; v->b = b;'],
 S=['while (v->l1 != 0 && v->p1.s[v->l1 - 1] == 47) { v->l1--; v->p1.s[v->l1] = 0; } while (v->l2 != 0 && v->p2.s[v->l2 - 1] == 47) { v->l2--; v->p2.s[v->l2] = 0; }','while (v->l1 && v->p1.s[v->l1 - 1] == 47) v->p1.s[--v->l1] = 0; while (v->l2 && v->p2.s[v->l2 - 1] == 47) v->p2.s[--v->l2] = 0;','while (v->l1 > 0 && v->p1.s[v->l1 - 1] == 47) { --v->l1; v->p1.s[v->l1] = 0; } while (v->l2 > 0 && v->p2.s[v->l2 - 1] == 47) { --v->l2; v->p2.s[v->l2] = 0; }']+['%s(v->p1.s, %sv->l1); %s(v->p2.s, %sv->l2);'%(x,y,x,y) for x,y in (('sl',''),('sl2','&'),('sl3',''))]),float(sys.argv[1]))
