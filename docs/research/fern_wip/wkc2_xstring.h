#ifndef WKC2_XSTRING_H
#define WKC2_XSTRING_H
/* basic_string of the SDK's C++ library (Dinkumware), char and u16, as
   the locale code from 0x101c000 up uses it. Files built with it need
   exceptions: "// flags: -O2". */
#include "wkc2.h"
#ifndef XS_AI  /* a file may define it as always_inline: the members that must not count against the inlining limit */
#define XS_AI
#endif
#ifndef XS_AIE  /* the same for erase, inside and _Chassign */
#define XS_AIE
#endif
#ifndef XS_AIG  /* the same for size, _Eos and _Grow */
#define XS_AIG
#endif
extern "C" u32 fn_00bbfd74(const u16* s);                        /* wcslen */
#ifdef XS_CPYT  /* memcpy is throw() */
extern "C" u16* fn_00bbffc0(u16* d, const u16* s, u32 n) throw();        /* wmemcpy */
#else
extern "C" u16* fn_00bbffc0(u16* d, const u16* s, u32 n);        /* wmemcpy */
#endif
extern "C" u16* fn_00bc0070(u16* d, u16 c, u32 n);               /* wmemset */
#ifdef XS_WMT  /* wmemmove is throw() */
extern "C" u16* fn_00bbfff0(u16* d, const u16* s, u32 n) throw();
#else
extern "C" u16* fn_00bbfff0(u16* d, const u16* s, u32 n);        /* wmemmove */
#endif
#ifdef XS_LENT  /* strlen declared throw() */
extern "C" u32 fn_00b93984(const char* s) throw();
#else
extern "C" u32 fn_00b93984(const char* s);                       /* strlen */
#endif
#ifdef XS_CPYT  /* memcpy is throw() */
extern "C" char* fn_00b90ec8(char* d, const char* s, u32 n) throw();     /* memcpy */
#else
extern "C" char* fn_00b90ec8(char* d, const char* s, u32 n);     /* memcpy */
#endif
#ifdef XS_MY2  /* memmove declared throw(), my() tests m_r < BUF (XS_MY2 2: only the throw()) */
extern "C" char* fn_00b9148c(char* d, const char* s, u32 n) throw();
#else
extern "C" char* fn_00b9148c(char* d, const char* s, u32 n);     /* memmove */
#endif
extern "C" char* fn_00b9c180(char* d, int c, u32 n) throw();            /* memset */
extern "C" void* fn_00bb3384(u32 n, int al);                     /* allocate */
extern "C" void fn_00bada68(void* p) throw();                            /* operator delete */
#ifdef XS_SYS
/* The middleware at 0xc60000 uses other entry points, and the memory functions as builtins (a move of zero bytes disappears). */
extern "C" { __SIZE_TYPE__ strlen(const char*) __asm__("fn_00bc8710"); void* memcpy(void*, const void*, __SIZE_TYPE__) __asm__("fn_00bc8580"); void* memmove(void*, const void*, __SIZE_TYPE__) __asm__("fn_00bc96b0"); }
struct Xb { void xlen() __asm__("fn_00bcde50"); void xran() __asm__("fn_00bcde40"); };
#else
struct Xb { void xlen() __asm__("fn_00bb34e4"); void xran() __asm__("fn_00bb392c"); };
#endif
template <class E> struct Bs;
template <class E> struct Tr;
template <> struct Tr<u16> {
  enum { BUF = 8 };
  static u32 len(const u16* s) { return fn_00bbfd74(s); }
  static u16* cpy(u16* d, const u16* s, u32 n) { return fn_00bbffc0(d, s, n); }
  static u16* mov(u16* d, const u16* s, u32 n) { return fn_00bbfff0(d, s, n); }
  static u16* set(u16* d, u32 n, u16 c) { return fn_00bc0070(d, c, n); }
#ifdef XS_TIDY_CALL
  static void tidy(Bs<u16>* t, bool built, u32 n) throw() __asm__("fn_0102b77c");
#endif
#ifdef XS_TIDY_CALL
  static Bs<u16>& replace(Bs<u16>* t, u32 o, u32 n0, const u16* q, u32 n) __asm__("fn_0102cd04");
#endif
  static bool grow(Bs<u16>* t, u32 n, bool trim) __asm__("fn_0102c820");
  static Bs<u16>& append(Bs<u16>* t, u32 n, u16 c) __asm__("fn_0102cb70");
  static Bs<u16>& assign(Bs<u16>* t, const Bs<u16>& s, u32 o, u32 n) __asm__("fn_0102d400");
};
template <> struct Tr<char> {
  enum { BUF = 16 };
#ifdef XS_SYS
  static u32 len(const char* s) { return strlen(s); }
  static char* cpy(char* d, const char* s, u32 n) { return (char*)memcpy(d, s, n); }
  static char* mov(char* d, const char* s, u32 n) { return (char*)memmove(d, s, n); }
  static bool grow(Bs<char>* t, u32 n, bool trim) __asm__("fn_00bcde30");
#else
  static u32 len(const char* s) { return fn_00b93984(s); }
  static char* cpy(char* d, const char* s, u32 n) { return fn_00b90ec8(d, s, n); }
  static char* mov(char* d, const char* s, u32 n) { return fn_00b9148c(d, s, n); }
  static bool grow(Bs<char>* t, u32 n, bool trim) __asm__("fn_00bce340");
#endif
#ifdef XS_FILLT
  static void tidyc(Bs<char>* t, bool built, u32 n) throw() __asm__("fn_010579a4");
#endif
  static char* set(char* d, u32 n, char c) { return fn_00b9c180(d, c, n); }
#ifdef XS_TIDY_CALL
  static void tidy(Bs<char>* t, bool built, u32 n) throw() __asm__("fn_010579a4");
#endif
#ifdef XS_TIDY_CALL
  static Bs<char>& replace(Bs<char>* t, u32 o, u32 n0, const char* q, u32 n) __asm__("fn_0104b044");
#endif
  static Bs<char>& append(Bs<char>* t, u32 n, char c) __asm__("fn_0104aec0");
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
#if defined(XS_MY2) && XS_MY2 + 0 != 2
  E* my() { return m_r < BUF ? u.b : u.p; }
#else
  E* my() { return BUF <= m_r ? u.p : u.b; }
#endif
  const E* my() const { return BUF <= m_r ? u.p : u.b; }
#ifdef XS_TIDY_CALL
  const E* cstr() const { return my(); }
#endif
  XS_AIG u32 size() const { return m_n; }
  u32 max_size() const { u32 n = (u32)-1 / sizeof(E); return n <= 1 ? 1 : n - 1; }
  XS_AIG void eos(u32 n) { as(my()[m_n = n], E()); }
  XS_AIE bool inside(const E* q) { if (q < my() || my() + m_n <= q) return false; else return true; }
#ifdef XS_DTD  /* _Tidy for the destructor: dead code makes it the last choice for inlining */
  void tidyd(bool built = false, u32 n = 0) { u32 q_ = n; q_ = q_ * 3 + 1; q_ = q_ * 4 + 1; q_ = q_ * 5 + 1; q_ = q_ * 6 + 1; q_ = q_ * 7 + 1; q_ = q_ * 8 + 1;
    if (!built) ;
    else if (BUF <= m_r) {
      E* p = u.p;
      if (0 < n) T::cpy(u.b, p, n);
      this->al.deallocate(p, m_r + 1);
    }
    m_r = BUF - 1;
    eos(n);
  }
#endif
  void tidy(bool built = false, u32 n = 0) {
#ifdef XS_TDW  /* dead code: the last choice for inlining */
    u32 q_ = n; q_ = q_ * 3 + 1; q_ = q_ * 4 + 1; q_ = q_ * 5 + 1; q_ = q_ * 6 + 1; q_ = q_ * 7 + 1; q_ = q_ * 8 + 1; q_ = q_ * 9 + 1; q_ = q_ * 10 + 1; q_ = q_ * 11 + 1; q_ = q_ * 12 + 1; q_ = q_ * 13 + 1; q_ = q_ * 14 + 1; q_ = q_ * 15 + 1; q_ = q_ * 16 + 1; q_ = q_ * 17 + 1; q_ = q_ * 18 + 1; q_ = q_ * 19 + 1; q_ = q_ * 20 + 1; q_ = q_ * 21 + 1; q_ = q_ * 22 + 1; 
#if XS_TDW == 3
    q_ = q_ * 3 + 1; q_ = q_ * 4 + 1; q_ = q_ * 5 + 1; q_ = q_ * 6 + 1; q_ = q_ * 7 + 1; q_ = q_ * 8 + 1; q_ = q_ * 9 + 1; q_ = q_ * 10 + 1; q_ = q_ * 11 + 1; q_ = q_ * 12 + 1; q_ = q_ * 13 + 1; q_ = q_ * 14 + 1; q_ = q_ * 15 + 1; q_ = q_ * 16 + 1; q_ = q_ * 17 + 1; q_ = q_ * 18 + 1; q_ = q_ * 19 + 1; q_ = q_ * 20 + 1; q_ = q_ * 21 + 1; q_ = q_ * 22 + 1; 
    q_ = q_ * 3 + 1; q_ = q_ * 4 + 1; q_ = q_ * 5 + 1; q_ = q_ * 6 + 1; q_ = q_ * 7 + 1; q_ = q_ * 8 + 1; q_ = q_ * 9 + 1; q_ = q_ * 10 + 1; q_ = q_ * 11 + 1; q_ = q_ * 12 + 1; q_ = q_ * 13 + 1; q_ = q_ * 14 + 1; q_ = q_ * 15 + 1; q_ = q_ * 16 + 1; q_ = q_ * 17 + 1; q_ = q_ * 18 + 1; q_ = q_ * 19 + 1; q_ = q_ * 20 + 1; q_ = q_ * 21 + 1; q_ = q_ * 22 + 1; 
#endif
#endif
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
#ifdef XS_FILLT  /* growth with _Tidy called */
  void copyt(u32 n, u32 old) {
    u32 r = n | MASK;
    if (max_size() < r) r = n;
    else if (r / 3 < m_r / 2 && m_r <= max_size() - m_r / 2) r = m_r + m_r / 2;
    E* p;
    try { p = this->al.allocate(r + 1); }
    catch (...) {
      r = n;
      try { p = this->al.allocate(r + 1); }
      catch (...) { T::tidyc(this, true, 0); throw; }
    }
    if (0 < old) T::cpy(p, my(), old);
    T::tidyc(this, true, 0);
    u.p = p; m_r = r;
    eos(old);
  }
  bool growt(u32 n, bool trim = false) {
    if (max_size() < n) ((Xb*)this)->xlen();
    if (m_r < n) copyt(n, m_n);
    else if (trim && n < BUF) tidy(true, n < m_n ? n : m_n);
    else if (n == 0) eos(0);
    return 0 < n;
  }
#endif
  XS_AIG bool grow(u32 n, bool trim = false) { return T::grow(this, n, trim); }
  bool growd(u32 n, bool trim);
  XS_AIE void chassign(u32 off, u32 n, E c) { if (n == 1) as(*(my() + off), c); else T::set(my() + off, n, c); }
  Bs& append(u32 n, E c) { return T::append(this, n, c); }
  Bs& appendd(u32 n, E c);
  XS_AI Bs& appendi(u32 n, E c) {
    if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen();
    u32 k;
    if (0 < n && grow(k = m_n + n)) { chassign(m_n, n, c); eos(k); }
    return *this;
  }
  XS_AIE Bs& erase(u32 off = 0, u32 n = (u32)-1) {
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
#if defined(XS_TIDY_CALL) || defined(XS_ERASED)
  Bs& erased(u32 off, u32 n);
#endif
  Bs& assign(const Bs& s, u32 o, u32 n) { return T::assign(this, s, o, n); }
  Bs& assignd(const Bs& s, u32 o, u32 n);
  XS_AI Bs& assigni(const Bs& s, u32 o, u32 n) {
    if (s.size() < o) ((Xb*)this)->xran();
    u32 k = s.size() - o;
    if (n < k) k = n;
    if (this == &s) erase((u32)(o + k)), erase(0, o);
    else if (grow(k)) { T::cpy(my(), s.my() + o, k); eos(k); }
    return *this;
  }
#ifdef XS_QN  /* construction from a range, assign inlined */
  XS_AI Bs& assignz(const E* q, u32 n) {
    if (inside(q)) return assigni(*this, q - my(), n);
    if (grow(n)) { T::cpy(my(), q, n); eos(n); }
    return *this;
  }
  XS_AI Bs(const E* q, u32 n) { tidy(); assignz(q, n); }
#endif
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
#ifdef XS_TIDY_CALL
  static u32 pdif(const E* a, const E* b) { return a == 0 ? 0 : a - b; }
  Bs& replacec(u32 o, u32 n0, const E* q, u32 n) { return T::replace(this, o, n0, q, n); }
  Bs& replace(E* b, E* e, const E* f, const E* l) {
    if (f == l) erase(pdif(b, my()), pdif(e, b)); else replacec(pdif(b, my()), pdif(e, b), f, l - f);
    return *this;
  }
  Bs& assign(const E* f, const E* l) { return replace(my(), my() + m_n, f, l); }
  void resize(u32 n) { if (n <= m_n) erase(n); else appendi(n - m_n, E()); }
#endif
  struct Inl {};
  Bs(const Bs& s, Inl) { tidy(); assigni(s, 0, (u32)-1); }
  Bs(const E* q) { tidy(); assign(q); }
#ifdef XS_EQ  /* operator=, reserve and at */
  XS_AI Bs& operator=(const Bs& s) { if (this != &s) assigni(s, 0, (u32)-1); return *this; }
  void reserve(u32 n = 0) { if (m_n <= n && m_r != n) { u32 z = m_n; if (grow(n, true)) eos(z); } }
  E& at(u32 i) { return my()[i]; }
#endif
#ifdef XS_CCI  /* copy constructor with assign inlined */
  XS_AI Bs(const Bs& s) { tidy(); assigni(s, 0, (u32)-1); }
#else
  Bs(const Bs& s) { tidy(); assign(s, 0, (u32)-1); }
#endif
  Bs() { tidy(); }
#ifdef XS_INS  /* append of a range and insert, inlined */
  XS_AI Bs& appends(const Bs& s, u32 o, u32 n) {
    if (s.size() < o) ((Xb*)this)->xran();
    u32 k = s.size() - o;
    if (k < n) n = k;
    if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen();
    if (0 < n && grow(k = m_n + n)) { T::cpy(my() + m_n, s.my() + o, n); eos(k); }
    return *this;
  }
  XS_AI Bs& appends(const E* q, u32 n) {
    if (inside(q)) return appends(*this, q - my(), n);
    if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen();
    u32 k;
    if (0 < n && grow(k = m_n + n)) { T::cpy(my() + m_n, q, n); eos(k); }
    return *this;
  }
  XS_AI Bs& insert(u32 o, u32 n, E c) {
    if (m_n < o) ((Xb*)this)->xran();
    if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen();
    u32 k;
    if (0 < n && grow(k = m_n + n)) { T::mov(my() + o + n, my() + o, m_n - o); chassign(o, n, c); eos(k); }
    return *this;
  }
#endif
#ifdef XS_APS  /* operator+= with append inlined */
  XS_AI Bs& operator+=(const Bs& s) { u32 n = s.size(); if (n == (u32)-1 || (u32)-1 - m_n <= n) ((Xb*)this)->xlen(); u32 k; if (0 < n && grow(k = m_n + n)) { T::cpy(my() + m_n, s.my(), n); eos(k); } return *this; }
  Bs& operator+=(E c) { return appendi(1, c); }
#endif
#ifdef XS_FILLG  /* construction from n characters, _Grow called; XS_FILLG 2 and 3: _Tidy called too */
#if XS_FILLG == 2
  Bs(u32 n, E c) { T::tidy(this, false, 0); assigng(n, c); }
#elif XS_FILLG == 3  /* the same with a dead call to the inline one */
  Bs(u32 n, E c) { T::tidy(this, false, 0); if (n == (u32)-2) tidy(); assigng(n, c); }
#else
  Bs(u32 n, E c) { tidy(); assigng(n, c); }
#endif
  Bs& assigng(u32 n, E c) { if (n == (u32)-1) ((Xb*)this)->xlen(); if (grow(n)) { chassign(0, n, c); eos(n); } return *this; }
#endif
#ifdef XS_FILL
  Bs(u32 n, E c) { tidy(); assign(n, c); }
  Bs& assign(u32 n, E c) { if (growi(n)) { chassign(0, n, c); eos(n); } return *this; }
  Bs& appendx(u32 n, E c) { if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen(); u32 k; if (0 < n && growi(k = m_n + n)) { chassign(m_n, n, c); eos(k); } return *this; }
#ifdef XS_FILLT
  Bs& appendy(u32 n, E c) { if ((u32)-1 - m_n <= n) ((Xb*)this)->xlen(); u32 k; if (0 < n && growt(k = m_n + n)) { chassign(m_n, n, c); eos(k); } return *this; }
#endif
#endif
#if defined(XS_TIDY_CALL) && !defined(XS_DTK) && !defined(XS_DTD) && !defined(XS_DTJ)
  ~Bs() { T::tidy(this, true, 0); }
#else
#ifdef XS_DTD
  __attribute__((always_inline)) ~Bs() { tidyd(true); }
#elif defined(XS_DTJ)  /* the plain one, with XS_TIDY_CALL defined for the rest */
  ~Bs() { tidy(true); }
#elif defined(XS_DTK)  /* _Tidy inlined or called by the size limit; the dead local stands for the base destructors */
  ~Bs() { u32 k_ = m_r; k_++; tidy(true); }
#elif defined(XS_DTIN)  /* destructor always inlined, _Tidy by the size limit */
  __attribute__((always_inline)) ~Bs() { tidy(true); }
#else
  ~Bs() { tidy(true); }
#endif
#endif
};
inline Bs<char>& Tr<char>::assign(Bs<char>* t, const Bs<char>& s, u32 o, u32 n) { return t->assigni(s, o, n); }
typedef Bs<u16> Ws;
typedef Bs<char> Ss;
#endif
