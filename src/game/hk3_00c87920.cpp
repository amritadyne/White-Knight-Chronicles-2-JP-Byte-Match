#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86620(void* a, int size); void fn_00c86700(void* a, int n, int size); u32 fn_00bc8710(const char* s) __attribute__((pure)); const char* fn_00bc9350(const char* s, const char* t) __attribute__((pure)); void* fn_00bc8580(void* d, const void* s, u32 n); }
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
template <class T> struct Array { T* d; int n; int c; Array() : d(0), n(0), c(0x80000000) {} ~Array() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } int cap() const { return c & 0x3fffffff; } void pushBack(const T& x) { if (n == cap()) fn_00c86620(this, sizeof(T)); d[n++] = x; } };
struct CharArray { char* d; int n; int c; CharArray() {} CharArray(char* p, int k, int m) : d(p), n(k), c(m) {} };
static inline void mc(char* d, const char* s, int n) { fn_00bc8580(d, s, n); }
struct String { CharArray a; int len() const { return a.n - 1; } String(char* p, int k) : a(p, k, k) {} String(const String&); ~String(); hkBool ends(const char* s) const __asm__("xe"); String rep(const String& f, const String& t, int all) const __asm__("xr"); };
hkBool String::ends(const char* s) const { const int m = len() - (int)fn_00bc8710(s); if (m < 0) return false; for (int i = 0; s[i]; i++) { if (a.d[m + i] != s[i]) return false; } return true; }
// as .xe 00c87920
