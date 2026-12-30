// Stops the base library: singletons in reverse order, error handler, memory.
#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" void fn_00c86620(void* a, int size);
template <class T> struct Array { T* d; int n; int c; Array() : d(0), n(0), c(0x80000000) {} ~Array() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } int cap() const { return c & 0x3fffffff; } int sz() const { return n; } T& operator[](int i) { return d[i]; } void pushBack(const T& x) { if (n == cap()) fn_00c86620(this, sizeof(T)); d[n++] = x; } void rm(int i) { n--; d[i] = d[n]; } };
template <class T, int N> struct Inplace : Array<T> { T b[N]; Inplace() { this->d = b; this->n = 0; this->c = N | 0x80000000; } };
struct RO; struct Node { void* (*create)(); Node* next; RO** value; };
extern Node* lbl_01557464;
struct hkBool { char v; hkBool& operator=(bool b) { v = b; return *this; } operator bool() const { return v != 0; } };
enum HR { OK = 0, FL = 1 };
struct RO { u16 sz; short rc; RO() : rc(1) {} virtual ~RO(); void rem() __asm__("fn_00c9151c"); void* operator new(u32 n) { RO* p = (RO*)TM->allocateChunk(n, 22); p->sz = n; return p; } };
struct Mid : RO { Mid() {} virtual ~Mid(); }; struct Strm : Mid { Strm() {} virtual ~Strm(); };
struct Err : RO { int q[8]; Err(void (*f)(const char*, void*), void* o) __asm__("fn_00c9a804"); virtual ~Err(); };
struct Mem { virtual void m0();virtual void m1();virtual void m2();virtual void m3();virtual void m4();virtual void m5();virtual void m6();virtual void m7();virtual void m8();virtual void m9();virtual void m10();virtual void m11();virtual void m12();virtual void m13();virtual void m14();virtual void m15();virtual void m16();virtual void m17(); virtual bool leaks(); virtual void l0();virtual void l1();virtual void l2();virtual void l3();virtual void l4();virtual void l5();virtual void l6();virtual void l7();virtual void l8();virtual void l9();virtual void l10();virtual void l11();virtual void l12();virtual void l13();virtual void l14(); virtual void stat(int a, int b, struct St* s); };
struct Tmem { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); };
struct St { int a; int b; int n; St() : a(0), b(0), n(0) {} ~St() __asm__("fn_00cc1ab0"); };
extern char g_init_01558b80; extern Strm* g_01558b98; extern Err* g_01558b94; extern Mem* g_01557290; extern char g_01558b9c; extern void (*g_01432e20)();
extern __thread struct Tms* tls_00e36834_0;
extern "C" { void fn_00c91630(int); void fn_00c90d88(void*); void fn_00c8e940(void*); void fn_00cc2e68(void*); }
template <class T> static inline void rep(T*& g, T* n) { if (g) g->rem(); g = n; }
static inline Mem* M() { return g_01557290; }
static inline Mem* M2() { Mem* const z = g_01557290; return z; }
HR stop() __asm__("xg");
HR stop() { HR r = OK; if (g_init_01558b80 == 1) { fn_00c91630(0); { Inplace<Node*, 128> a; for (Node* s = lbl_01557464; s; s = s->next) a.pushBack(s); for (int i = a.sz() - 1; i >= 0; i--) { (*a[i]->value)->rem(); *a[i]->value = 0; } } if (g_01558b9c && g_01432e20) { g_01432e20(); g_01558b9c = 0; } rep(g_01558b94, (Err*)0); rep(g_01558b98, (Strm*)0); if (tls_00e36834_0) fn_00cc2e68(tls_00e36834_0); if (TM) { ((Tmem*)TM)->v3(); fn_00c8e940(0); } if (g_01557290->leaks()) { Mem* const q = g_01557290; St s; q->stat(0, 1, &s); r = s.n > 0 ? FL : OK; } fn_00c90d88(0); g_init_01558b80 = 0; } return r; }
// as .xg 00c99bd0
