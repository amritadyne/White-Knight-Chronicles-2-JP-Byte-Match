from hv1 import *; import gmk,itertools
h=H()
k0=h.index('struct TM_ {'); k1=h.index('\n',k0)
h=h[:k0]+'''struct Fe { Fe* m_n; }; struct Rw { Fe* h; int n; };
struct TM_ { u32 p[9]; int m_24; Rw m_28[40]; void* ga(int r, int c) __asm__("fn_00c8e418"); void put(int r, void* p, int c) __asm__("fn_00c8e590"); void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930");
  void* gt(int r, int c) { Rw& w = m_28[r]; Fe* p = w.h; if (p) { w.n--; w.h = p->m_n; return p; } return ga(r, c); }
  void fr(int r, void* p, int c) { if (m_28[r].n >= m_24) { put(r, p, c); } else { Rw& w = m_28[r]; w.n++; Fe* f = (Fe*)p; f->m_n = w.h; w.h = f; } } };'''+h[k1:]
t=h+'''
struct Ck { int m_0; int p[3]; void* operator new(__SIZE_TYPE__) { return TM->gt(11, 32); } void operator delete(void* p) { TM->fr(11, p, 32); } Ck() : m_0(0) {} char* bg() { return (char*)(this + 1); } char* en() { return (char*)this + (m_0 + 16); } };
struct At { u8 ty; u8 b, c; u8 sz; int nq() const { return sz >> 4; } };
struct Wa { u32 w[8]; };
extern "C" char* wrp(Wa* a, At* t, void* r) __asm__("fn_00e7abb0");
template <class T> struct Aq : Ar<T> { void ia(int i, const T& v) { const int m = this->n, k = m + 1; this->rv(k); for (int j = m - i - 1; j >= 0; j--) this->d[i + 1 + j] = this->d[i + j]; this->n = k; } };
static inline void cq(void* d, const void* s, int n) { V4* a = (V4*)d; const V4* b = (const V4*)s; do { *a++ = *b++; } while (--n > 0); }
extern "C" void fn_00e7ca30(Aq<Ck*>& ch, const Wa* a) {
  Ck* src = ch[0]; Ck* dst = new Ck; char* in = src->bg(); char* end = src->en(); int rd = 1, wr = 0; Ck* sp = 0; char* beg = dst->bg(); char* out = beg;
  for (;;) {
    cq(out, in, ((At*)in)->nq()); Wa w = *a; At* o = (At*)out; in += ((At*)in)->sz;
    switch (o->ty & 0xf7) { case 1: out += 16; break; case 2: case 3: case 6: out = wrp(&w, o, out + 16); break; case 4: case 5: out = wrp(&w, o, out + 32); break; default: break; }
    if (in == end) { if (sp) delete sp; if (rd >= ch.n) break; sp = src; src = ch[rd++]; in = src->bg(); end = src->en(); }
    if (((At*)in)->sz + (out - beg) > 416) { dst->m_0 = out - beg; if (wr >= rd) { ch.ia(rd, 0); rd++; } ch[wr] = dst; if (!sp) sp = new Ck; dst = sp; sp = 0; wr++; beg = out = dst->bg(); } }
  dst->m_0 = out - beg; ch.ss(wr + 1); ch[wr] = dst; delete src; }
// as .fn_00e7ca30 00e7ca30
'''
if __name__=='__main__': go('00e7ca30',t,w=170,m=90)
