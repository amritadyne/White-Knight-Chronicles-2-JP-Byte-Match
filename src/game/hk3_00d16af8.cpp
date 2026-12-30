#include "wkc2.h"
extern int pad0; extern int pad1; extern int pad2; extern int pad3; 
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); void* sa(int n, int c) __asm__("fn_00c8fe78"); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory* TM;
extern "C" void* fn_00c86d2c(void*, const void*, int); extern "C" char* fn_00c87a30(const char*);
struct It { int v; const char* n; }; struct Cl { const char* n; const It* it; int k; void* a; u32 f; };
template<class T> static inline T* al(int n) { return (T*)TM->sa(n * sizeof(T), 6); }
template<class T> static inline T* cp(const T* s, int n) { T* d = (T*)TM->sa(n * sizeof(T), 6); fn_00c86d2c(d, s, n * sizeof(T)); return d; }
extern "C" Cl* xg(void* me, Cl* s, int n);
Cl* xg(void* me, Cl* s, int n) { Cl* d = 0; if (s) { d = cp(s, n); int i; for (i = 0; i < n; i++) { const Cl& w = s[i]; Cl& c = d[i]; c.n = fn_00c87a30(c.n); c.a = 0; c.it = al<It>(c.k); fn_00c86d2c((void*)c.it, (i + s)->it, c.k * sizeof(It)); for (int j = 0; j < c.k; j++) { const_cast<It*>(c.it)[j].n = fn_00c87a30(c.it[j].n); } } } return d; }
// as .xg 00d16af8
