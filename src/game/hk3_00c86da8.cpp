#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86620(void* a, int size); void fn_00c86700(void* a, int n, int size); u32 fn_00bc8710(const char* s) __attribute__((pure)); const char* fn_00bc9350(const char* s, const char* t); void* fn_00bc8580(void* d, const void* s, u32 n); }
struct hkBool { char v; hkBool() {} hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
template <class T> struct Array { T* d; int n; int c; Array() : d(0), n(0), c(0x80000000) {} Array(T* b, int k) : d(b), n(0), c(k | 0x80000000) {} ~Array() { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } int cap() const { return c & 0x3fffffff; } int sz() const { return n; } void rs() { if (n == cap()) fn_00c86620(this, sizeof(T)); } T& e1() { rs(); return d[n++]; } void pb(const T& x) { if (n == cap()) fn_00c86620(this, sizeof(T)); const int k = n; d[k] = x; n = k + 1; }  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } };
template <class T, int N> struct Inplace : Array<T> { T b[N]; Inplace() : Array<T>(b, N) {} };
struct CharArray { char* d; int n; int c; CharArray() {} int sz() const { return n; } char* be() { return d; } const char* be() const { return d; } void own(char* p, int k) { if (d != p) { if (c >= 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(char), 24); d = p; n = k; c = k; } else setSize(k); }  CharArray(char* p, int k, int m) : d(p), n(k), c(m) {} int cap() const { return c & 0x3fffffff; } void setSize(int k) { if (cap() < k) { const int m = 2 * cap(); fn_00c86700(this, k < m ? m : k, sizeof(char)); } n = k; } };
static inline void mc(char* d, const char* s, int n) { fn_00bc8580(d, s, n); }
struct String { CharArray a; int len() const { return a.n - 1; } String(char* p, int k) : a(p, k, k) {} String(const String&); ~String(); hkBool irep(const String& f, const String& t, int all) __asm__("xi"); hkBool ends(const char* s) const __asm__("xe"); String rep(const String& f, const String& t, int all) const __asm__("xr"); };
static inline const char* nxt(const char* p, int k, const char* n, int all) { return all ? fn_00bc9350(p + k, n) : 0; }
hkBool fa(const char* h, const char* n, Array<int>& r, int all) __asm__("xg");
hkBool fa(const char* h, const char* n, Array<int>& r, int all) { int k = fn_00bc8710(n); const char* p = h; p = fn_00bc9350(p, n); hkBool f = false; while (p) { f = true; r.pb(p - h); p = all ? fn_00bc9350((const char*)((u32)p + k), n) : 0; } return f; }
// as .xg 00c86da8
