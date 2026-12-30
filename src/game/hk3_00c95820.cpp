// Writes the C++ name of a member's type into a buffer.
#include "wkc2.h"
struct Memory { void* allocateChunk(int n, int cls) __asm__("fn_00c8f588"); void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread Memory* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c86700(void* a, int n, int size); int fn_00c86adc(const char* s); void* fn_00c86d2c(void* d, const void* s, int n); void fn_00c86f90(char* d, const char* s, int n); }
struct CharArray { char* d; int n; int c; CharArray(int k) : d((char*)TM->allocateChunk(k, 24)), n(k), c(k) {} ~CharArray() { if (c >= 0) TM->deallocateChunk(d, c & 0x3fffffff, 24); } int cap() const { return c & 0x3fffffff; } int sz() const { return n; } void reserve(int k) { if (cap() < k) { const int q = 2 * cap(); fn_00c86700(this, k < q ? q : k, 1); } } void setSize(int k) { reserve(k); n = k; } };
struct String { CharArray a; String() : a(1) { a.d[0] = 0; } int len() const { return a.n - 1; } String& operator=(const char* s) { if (s && s[0]) { const int k = fn_00c86adc(s) + 1; a.setSize(k); fn_00c86d2c(a.d, s, k); } else { a.setSize(1); a.d[0] = 0; } return *this; } void print(const char* f, ...) __asm__("fn_00c889d8"); };
struct Cls { const char* nm() const __asm__("fn_00c92978"); }; struct Enm { const char* name; }; struct Ty { int type; const char* name; short size; short align; }; extern const Ty g_01557528[];
enum Tp { T0, T1 = 255 };
struct Mb { const char* name; const Cls* cls; const Enm* en; u8 type; u8 sub; short n; u16 flags; void arr(String& s, const char* a, const char* cn) const { const int q = sub; if (q <= 19 || q == 29 || q == 33) s.print("%s&lt;%s&gt;", a, g_01557528[q].name); else if (q == 20) { if (cls) s.print("%s&lt;%s*&gt;", a, cn); else s.print("%s&lt;void*&gt;", a); } else if (q == 25) s.print("%s&lt;struct %s&gt;", a, cn); else if (q == 28) s.print("%s&lt;struct hkVariant&gt;", a); } int tn(char* b, int k) const __asm__("xg"); };
int Mb::tn(char* b, int k) const { const Tp t = (Tp)type; const char* const cn = cls ? cls->nm() : "unknown"; const char* const e = en ? en->name : "unknown"; String s;
 if (t <= 19 || t == 27 || t == 29 || t == 32 || t == 33) { if (n == 0) s = g_01557528[t].name; else s.print("%s[%i]", g_01557528[t].name, n); }
 else if (t == 20) { if (cls) s.print("struct %s*", cls->nm()); else if (sub == 2) s = "char*"; else s = "void*"; }
 else if (t == 22 || t == 26) { const char* a; const int q = sub; if (t == 22) a = "hkArray"; else a = "hkSimpleArray"; if (q <= 19 || q == 29 || q == 33) s.print("%s&lt;%s&gt;", a, g_01557528[q].name); else if (q == 20) { if (cls) s.print("%s&lt;%s*&gt;", a, cn); else s.print("%s&lt;void*&gt;", a); } else if (q == 25) s.print("%s&lt;struct %s&gt;", a, cn); else if (q == 28) s.print("%s&lt;struct hkVariant&gt;", a); } else if (t == 24) s.print("enum %s", e); else if (t == 31) s.print("flags %s", e); else if (t == 25) { if (n == 0) s.print("struct %s", cn); else s.print("struct %s[%i]", cn, n); }
 fn_00c86f90(b, s.a.d, k); return s.len(); }
// as .xg 00c95820
