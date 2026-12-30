// Starts the base library: memory, error handler, singletons.
#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" void fn_00c86620(void* a, int size);
template <class T> struct Array { T* d; int n; int c; Array() : d(0), n(0), c(0x80000000) {} ~Array() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } int cap() const { return c & 0x3fffffff; } int sz() const { return n; } T& operator[](int i) { return d[i]; } void pushBack(const T& x) { if (n == cap()) fn_00c86620(this, sizeof(T)); d[n++] = x; } void rm(int i) { n--; d[i] = d[n]; } };
struct Node { void* (*create)(); Node* next; void** value; };
extern Node* lbl_01557464;
struct hkBool { char v; hkBool& operator=(bool b) { v = b; return *this; } operator bool() const { return v != 0; } };
struct Mem;
enum HR { OK = 0, FL = 1 };
struct RO { u16 sz; short rc; RO() : rc(1) {} virtual ~RO(); void rem() __asm__("fn_00c9151c"); void* operator new(u32 n) { RO* p = (RO*)TM->allocateChunk(n, 22); p->sz = n; return p; } };
struct Mid : RO { Mid() {} virtual ~Mid(); }; struct Strm : Mid { Strm() {} virtual ~Strm(); };
struct Err : RO { int q[8]; Err(void (*f)(const char*, void*), void* o) __asm__("fn_00c9a804"); virtual ~Err(); };
static inline void initNodes() { Array<Node*> todo; Node** prev = &lbl_01557464; Node* s = lbl_01557464; while (s) { if (*s->value == 0) { void* const v = s->create(); if (v) { *s->value = v; prev = &s->next; s = s->next; } else { todo.pushBack(s); Node* const o = *prev; s = s->next; o->next = 0; *prev = s; } } else { prev = &s->next; s = s->next; } } while (todo.sz()) { for (int i = todo.sz() - 1; i >= 0; i--) { Node* const q = todo[i]; void* const v = q->create(); if (v) { *q->value = v; *prev = q; prev = &q->next; todo.rm(i); } } } }
struct Sys { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void init(); };
extern hkBool g_init_01558b80; extern Strm* g_01558b98; extern Err* g_01558b94; extern Sys* g_01558b84;
template <class T> static inline void rep(T*& g, T* n) { if (g) g->rem(); g = n; }
extern "C" { void fn_00c90d88(void*); void fn_00c8e940(void*); void fn_00cc2f50(); }
HR start(void* m, void* tm, void (*f)(const char*, void*), void* o) __asm__("xg");
static inline HR er(void (*f)(const char*, void*), void* o, const char* z) { f(z, o); return FL; }
HR start(void* m, void* tm, void (*f)(const char*, void*), void* o) { if (g_init_01558b80) return OK; if (m) { fn_00c90d88(m); if (tm) { fn_00c8e940(tm); fn_00cc2f50(); } else { char msg[] = "No thread memory manager specified. \t\t\t\t\t\t\t\t\t  You must specify a thread memory manager when initializing hkBaseSystem."; f(msg, o); return FL; } } else { char msg[] = "No memory manager system specified. \t\t\t\t\t\t\t\t You must specify a memory manager when initializing hkBaseSystem. \t\t\t\t\t\t\t\t Use hkPoolMemory if no memory manager is present or no custom memory \t\t\t\t\t\t\t\t manager is available."; f(msg, o); return FL; } rep(g_01558b98, new Strm); rep(g_01558b94, new Err(f, o)); initNodes(); g_01558b84->init(); g_init_01558b80 = 1; return OK; }
// as .xg 00c9a080
