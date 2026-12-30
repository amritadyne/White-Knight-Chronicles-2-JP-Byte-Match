#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86700(void* a, int n, int size); u32 fn_00bc8710(const char* s) __attribute__((pure)); void* fn_00bc8580(void* d, const void* s, u32 n); }
struct CharArray { char* d; int n; int c; CharArray() {} CharArray(char* p, int k, int m) : d(p), n(k), c(m) {} int cap() const { return c & 0x3fffffff; } void reserve(int k) { if (cap() < k) { const int m = 2 * cap(); fn_00c86700(this, k < m ? m : k, sizeof(char)); } } void setSize(int k) { reserve(k); n = k; } };
static inline void mc(char* d, const char* s, int n) { fn_00bc8580(d, s, n); }
#define sl fn_00bc8710
struct String { CharArray a; int len() const { return a.n - 1; } String(char* p, int k) : a(p, k, k) {} String(const String&); ~String(); String add(const char* s) const __asm__("xg"); };
String String::add(const char* s) const { const int l = len(); const int k = sl(s); char* p = (char*)TM->allocateChunk(l + k + 1, 23); mc(p, a.d, l); mc(p + l, s, k + 1); return String(p, l + k + 1); }
// as .xg 00c87c1c
