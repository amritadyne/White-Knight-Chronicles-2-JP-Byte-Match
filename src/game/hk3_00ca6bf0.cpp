// Reads from a buffer made of fixed size sectors.
#include "wkc2.h"
extern "C" { void* fn_00c86d2c(void* d, const void* s, int n); }
struct hkBool { char v; hkBool(bool b) : v(b) {} hkBool(const hkBool& o) : v(o.v) {} operator bool() const { return v != 0; } };
static inline int mn(int a, int b) { return a < b ? a : b; }
template <class T> struct Array { T* d; int n; int c; int sz() const { return n; } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } };
struct Track { int per; int last; Array<u8*> s; int size() const { return (s.sz() - 1) * per + last; } int ss(int k) const { return k < s.sz() - 1 ? per : last; } void rd(void* p, int off, int n) { int k = off / per; off = off - per * k; while (n > 0) { const int sp = (k < s.sz() - 1 ? per : last) - off; const u8* const q = s[k] + off; k++; if (n <= sp) { fn_00c86d2c(p, q, n); return; } fn_00c86d2c(p, q, sp); p = (char*)p + sp; n -= sp; off = 0;  } }
};
struct In { virtual ~In(); virtual void a(); virtual void b(); virtual hkBool ok() const; int rc; Track* t; int pos; int read(void* p, int n) __asm__("xg"); };
int In::read(void* p, int n) { int r = 0; if (ok()) { r = mn(n, t->size() - pos); t->rd(p, pos, r); pos += n; } return r; }
// as .xg 00ca6bf0
