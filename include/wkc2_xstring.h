#ifndef WKC2_XSTRING_H
#define WKC2_XSTRING_H
/* basic_string of the SDK's C++ library (Dinkumware), char and u16, as
   the locale code from 0x101c000 up uses it. Files built with it need
   exceptions: "// flags: -O2". */
#include "wkc2.h"
extern "C" u32 fn_00bbfd74(const u16* s);                        /* wcslen */
extern "C" u16* fn_00bbffc0(u16* d, const u16* s, u32 n);        /* wmemcpy */
extern "C" u16* fn_00bc0070(u16* d, u16 c, u32 n);               /* wmemset */
extern "C" u16* fn_00bbfff0(u16* d, const u16* s, u32 n);        /* wmemmove */
extern "C" u32 fn_00b93984(const char* s);                       /* strlen */
extern "C" char* fn_00b90ec8(char* d, const char* s, u32 n);     /* memcpy */
extern "C" char* fn_00b9148c(char* d, const char* s, u32 n);     /* memmove */
extern "C" char* fn_00b93d04(char* d, int c, u32 n);             /* memset */
extern "C" void* fn_00bb3384(u32 n, int al);                     /* allocate */
extern "C" void fn_00bada68(void* p) throw();                            /* operator delete */
struct Xb { void xlen() __asm__("fn_00bb34e4"); void xran() __asm__("fn_00bb392c"); };
template <class E> struct Bs;
template <class E> struct Tr;
template <> struct Tr<u16> {
  enum { BUF = 8 };
  static u32 len(const u16* s) { return fn_00bbfd74(s); }
  static u16* cpy(u16* d, const u16* s, u32 n) { return fn_00bbffc0(d, s, n); }
  static u16* mov(u16* d, const u16* s, u32 n) { return fn_00bbfff0(d, s, n); }
  static u16* set(u16* d, u32 n, u16 c) { return fn_00bc0070(d, c, n); }
  static bool grow(Bs<u16>* t, u32 n, bool trim) __asm__("fn_0102c820");
  static Bs<u16>& append(Bs<u16>* t, u32 n, u16 c) __asm__("fn_0102cb70");
  static Bs<u16>& assign(Bs<u16>* t, const Bs<u16>& s, u32 o, u32 n) __asm__("fn_0102d400");
};
template <> struct Tr<char> {
  enum { BUF = 16 };
  static u32 len(const char* s) { return fn_00b93984(s); }
  static char* cpy(char* d, const char* s, u32 n) { return fn_00b90ec8(d, s, n); }
  static char* mov(char* d, const char* s, u32 n) { return fn_00b9148c(d, s, n); }
  static char* set(char* d, u32 n, char c) { return fn_00b93d04(d, c, n); }
  static bool grow(Bs<char>* t, u32 n, bool trim) __asm__("fn_00bce340");
  static Bs<char>& append(Bs<char>* t, u32 n, char c);
  static inline Bs<char>& assign(Bs<char>* t, const Bs<char>& s, u32 o, u32 n);
};
template <class E> struct Al { char al; E* allocate(u32 n) { return (E*)fn_00bb3384(n * sizeof(E), sizeof(E)); } void deallocate(E* p, u32) { fn_00bada68(p); } };
template <class E> struct Bv { Al<E> al; };
template <class E> struct Bs : Bv<E> {
  typedef Tr<E> T;
  enum { BUF = T::BUF, MASK = sizeof(E) <= 1 ? 15 : 7 };
  union { E b[BUF]; E* p; } u;
  u32 m_n, m_r;
  static void as(E& a, const E& b) { a = b; }
  E* my() { return BUF <= m_r ? u.p : u.b; }
  const E* my() const { return BUF <= m_r ? u.p : u.b; }
  u32 size() const { return m_n; }
  u32 max_size() const { u32 n = (u32)-1 / sizeof(E); return n <= 1 ? 1 : n - 1; }
  void eos(u32 n) { as(my()[m_n = n], E()); }
  bool inside(const E* q) { if (q < my() || my() + m_n <= q) return false; else return true; }
  void tidy(bool built = false, u32 n = 0) {
    if (!built) ;
    else if (BUF <= m_r) {
      E* p = u.p;
      if (0 < n) T::cpy(u.b, p, n);
      this->al.deallocate(p, m_r + 1);
    }
    m_r = BUF - 1;
    eos(n);
  }
  void copy(u32 n, u32 old) {
    u32 r = n | MASK;
    if (max_size() < r) r = n;
    else if (r / 3 < m_r / 2 && m_r <= max_size() - m_r / 2) r = m_r + m_r / 2;
    E* p;
    try { p = this->al.allocate(r + 1); }
    catch (...) {
      r = n;
      try { p = this->al.allocate(r + 1); }
      catch (...) { tidy(true); throw; }
    }
    if (0 < old) T::cpy(p, my(), old);
    tidy(true);
    u.p = p; m_r = r;
    eos(old);
  }
  bool growi(u32 n, bool trim = false) {
    if (max_size() < n) ((Xb*)this)->xlen();
    if (m_r < n) copy(n, m_n);
    else if (trim && n < BUF) tidy(true, n < m_n ? n : m_n);
    else if (n == 0) eos(0);
    return 0 < n;
  }
  bool grow(u32 n, bool trim = false) { return T::grow(this, n, trim); }
  bool growd(u32 n, bool trim);
  void chassign(u32 off, u32 n, E c) { if (n == 1) as(*(my() + off), c); else T::set(my() + off, n, c); }
  Bs& append(u32 n, E c) { return T::append(this, n, c); }
  Bs& appendd(u32 n, E c);
  Bs& appendi(u32 n, E c) {
    if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen();
    u32 k;
    if (0 < n && grow(k = m_n + n)) { chassign(m_n, n, c); eos(k); }
    return *this;
  }
  Bs& erase(u32 off = 0, u32 n = (u32)-1) {
    if (m_n < off) ((Xb*)this)->xran();
    u32 k = m_n - off;
    if (k < n) n = k;
    if (0 < n) {
      T::mov(my() + off, my() + off + n, k - n);
      u32 s = m_n - n;
      eos(s);
    }
    return *this;
  }
  Bs& assign(const Bs& s, u32 o, u32 n) { return T::assign(this, s, o, n); }
  Bs& assignd(const Bs& s, u32 o, u32 n);
  Bs& assigni(const Bs& s, u32 o, u32 n) {
    if (s.size() < o) ((Xb*)this)->xran();
    u32 k = s.size() - o;
    if (n < k) k = n;
    if (this == &s) erase((u32)(o + k)), erase(0, o);
    else if (grow(k)) { T::cpy(my(), s.my() + o, k); eos(k); }
    return *this;
  }
  Bs& assign(const E* q, u32 n) {
    if (inside(q)) return assign(*this, q - my(), n);
    if (grow(n)) { T::cpy(my(), q, n); eos(n); }
    return *this;
  }
  Bs& assign(const E* q) { return assign(q, T::len(q)); }
  Bs& replace(u32 o, u32 n0, const Bs& s, u32 ro, u32 n) {
    if (m_n < o || s.m_n < ro) ((Xb*)this)->xran();
    if (m_n - o < n0) n0 = m_n - o;
    u32 k = s.m_n - ro;
    if (k < n) n = k;
    if ((u32)-1 - n <= m_n - n0) ((Xb*)this)->xlen();
    u32 m = m_n - n0 - o;
    u32 ns = m_n + n - n0;
    if (m_n < ns) grow(ns);
    if (this != &s) {
      T::mov(my() + o + n, my() + o + n0, m);
      T::cpy(my() + o, s.my() + ro, n);
    } else if (n <= n0) {
      T::mov(my() + o, my() + ro, n);
      T::mov(my() + o + n, my() + o + n0, m);
    } else if (ro <= o) {
      T::mov(my() + o + n, my() + o + n0, m);
      T::mov(my() + o, my() + ro, n);
    } else if (o + n0 <= ro) {
      T::mov(my() + o + n, my() + o + n0, m);
      T::mov(my() + o, my() + (ro + n - n0), n);
    } else {
      T::mov(my() + o, my() + ro, n0);
      T::mov(my() + o + n, my() + o + n0, m);
      T::mov(my() + o + n0, my() + ro + n, n - n0);
    }
    eos(ns);
    return *this;
  }
  Bs& replaced(u32 o, u32 n0, const E* q, u32 n);
  Bs& replacei(u32 o, u32 n0, const E* q, u32 n) {
    if (inside(q)) return replace(o, n0, *this, q - my(), n);
    if (m_n < o) ((Xb*)this)->xran();
    if (m_n - o < n0) n0 = m_n - o;
    if ((u32)-1 - n <= m_n - n0) ((Xb*)this)->xlen();
    u32 m = m_n - n0 - o;
    if (n < n0) T::mov(my() + o + n, my() + o + n0, m);
    u32 k;
    if ((0 < n || 0 < n0) && grow(k = m_n + n - n0)) {
      if (n0 < n) T::mov(my() + o + n, my() + o + n0, m);
      T::cpy(my() + o, q, n);
      eos(k);
    }
    return *this;
  }
  struct Inl {};
  Bs(const Bs& s, Inl) { tidy(); assigni(s, 0, (u32)-1); }
  Bs(const E* q) { tidy(); assign(q); }
  Bs(const Bs& s) { tidy(); assign(s, 0, (u32)-1); }
  Bs() { tidy(); }
  ~Bs() { tidy(true); }
};
inline Bs<char>& Tr<char>::assign(Bs<char>* t, const Bs<char>& s, u32 o, u32 n) { return t->assigni(s, o, n); }
typedef Bs<u16> Ws;
typedef Bs<char> Ss;
#endif
