#include "wkc2.h"
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory* TM;
template<class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if ((c & 0x80000000) == 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int sz() const { return n; } };
struct Nd { float v[8]; u16 c[8]; Ar<Nd*> ch; double tt; Nd* pa; const char* nm; int fl; int ix; };
struct Os { u32 a[3]; Os(Ar<char>& b) __asm__("fn_00ca281c"); ~Os() __asm__("fn_00ca2238"); void pc(char c) __asm__("fn_00ca2098"); void pf(const char* f, ...) __asm__("fn_00ca2ce4"); Os& operator<<(const char* s) __asm__("fn_00ca2abc"); };
struct Op { int w0, cw, in, w3; u8 tr; Nd* cu; char c0, c1; };
struct Bs { Ar<char> b; Os o; Bs() : o(b) {} };
static inline void sp(Os& o, int n) { for (int i = 0; i < n; i++) o.pc(' '); }
static inline void pd(Bs& s, const Op& o, int d, int i) { sp(s.o, o.w0 + (d - 1) * o.w3 + i * o.cw - s.b.sz()); }
void xg(Os& os, const Nd* n, int d, int a, int b, const Op& o) __asm__("xg");
void xg(Os& os, const Nd* n, int d, int a, int b, const Op& o) {
  Bs s;
  if (d) {
    if (o.tr) s.o.pc(o.cu == n ? o.c0 : ' ');
    sp(s.o, (d - 1) * o.in);
    if (o.tr) { if (n->ch.sz() > 0) s.o.pc((n->fl & 1) ? o.c1 : o.c0); else s.o.pc(' '); }
    const int m = a + b; int t = 0; for (int i = 0; i < m; i++) t += n->c[i];
    s.o.pf("%s (%i) ", n->nm, t);
    int c0 = 0; int c1 = 0; float s1 = 0; float s0 = 0;
    int i;
    for (i = 0; i < m; i++) {
      pd(s, o, d, i);
      s.o.pf("%-6.3f (%i)", n->v[i], n->c[i]);
      if (i < a) { s0 += n->v[i]; c0 += n->c[i]; } else { s1 += n->v[i]; c1 += n->c[i]; }
    }
    int k = a + b; if (a > 1) { pd(s, o, d, k++); s.o.pf("%-6.3f (%i)", s0 / a, c0); } if (b > 1) { pd(s, o, d, k); s.o.pf("%-6.3f (%i)", s1 / b, c1); }
    os << s.b.d; os.pc('\n');
  }
  if (!o.tr || (n->fl & 1)) { for (int i = 0; i < n->ch.sz(); i++) xg(os, n->ch[i], d + 1, a, b, o); }
}
// as .xg 00cc43a0
