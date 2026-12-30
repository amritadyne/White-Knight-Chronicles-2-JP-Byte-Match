#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86700(void* a, int n, int size); u32 fn_00bc8710(const char* s) __attribute__((pure)); void* fn_00bc8580(void* d, const void* s, u32 n); }
struct CharArray { char* d; int n; int c; CharArray() {} CharArray(char* p, int k, int m) : d(p), n(k), c(m) {} int cap() const { return c & 0x3fffffff; } void reserve(int k) { if (cap() < k) { const int m = 2 * cap(); fn_00c86700(this, k < m ? m : k, sizeof(char)); } } void setSize(int k) { reserve(k); n = k; } };
static inline void mc(char* d, const char* s, int n) { fn_00bc8580(d, s, n); }
struct String { CharArray a; int len() const { return a.n - 1; } String(char* p, int k) : a(p, k, k) {} String(const String&); ~String(); String rep(char c, char w, int all) const __asm__("xg"); };
static inline char* al(const CharArray& q) { return (char*)TM->allocateChunk(q.n, 23); }
static inline void cp(char* p, const CharArray& q) { mc(p, q.d, q.n); }
static inline void lp(char* p, char c, char w, int all, const CharArray& q) { for (int i = 0; i < q.n - 1; i++) { if (p[i] == c) { p[i] = w; if (!all) break; } } }
static inline void ze(char* p, const CharArray& q) { p[q.n - 1] = 0; }
static inline String mk(char* p, const CharArray& q) { return String(p, q.n); }
String String::rep(char c, char w, int all) const { char* p = al(a); cp(p, a); for (int i = 0; i < a.n - 1; i++) { if (p[i] == c) { p[i] = w; if (!all) break; } } p[a.n - 1] = 0; return mk(p, a); }
// as .xg 00c87aa0
