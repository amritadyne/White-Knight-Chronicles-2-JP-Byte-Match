// A growing buffer made of fixed size sectors: append a block, append another buffer.
#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86620(void* a, int size); void* fn_00c86d2c(void* d, const void* s, int n); }
template <class T> struct Array { T* d; int n; int c; int cap() const { return c & 0x3fffffff; } int sz() const { return n; } T& operator[](int i) { return d[i]; } void pushBack(const T& x) { if (n == cap()) fn_00c86620(this, sizeof(T)); d[n++] = x; } void cad() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); d = 0; n = 0; c = (c & 0x40000000) | 0x80000000; } };
struct Track { int per; int last; Array<u8*> s; __attribute__((always_inline)) void wr(const void* p, int n) __asm__("xw"); void mv(Track& o) __asm__("NM"); };
void Track::wr(const void* p, int n) { int k = s.sz() - 1; int& left = n; if (left > 0) do { int sp = per - last; if (sp == 0) { u8* const z = (u8*)TM->allocateChunk(per, 1); k++; s.pushBack(z); last = 0; sp = per; } u8* z2 = s[k]; z2 += last; if (left <= sp) { fn_00c86d2c(z2, p, left); last += left; return; } else { fn_00c86d2c(z2, p, sp); last = per; p = (const char*)p + sp; left -= sp; } } while (left > 0); }
struct Out { virtual ~Out(); int rc; Track* t; int write(const void* p, int n) __asm__("xg"); };
int Out::write(const void* p, int n) { t->wr(p, n); return n; }
// as .xg 00ca74d8
// as .xw 00ca6398
