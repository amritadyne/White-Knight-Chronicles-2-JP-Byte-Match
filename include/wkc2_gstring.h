#ifndef WKC2_GSTRING_H
#define WKC2_GSTRING_H
#ifndef GS_GROW
#define GS_GROW growi
#endif
#ifndef GS_AS
#define GS_AS
#endif
#ifndef GS_AI
#define GS_AI
#endif
/* The game's std::string (basic_string<char> of the SDK's C++ library) and the
   library's exceptions, as the code at 0xbd0000-0xc12000 uses them ("// flags: -O2").
   GS_GROW: growi (growth inlined) or grow (call of fn_00bdf238) in assign.
   GS_TIDY_CALL: constructors and the destructor call _Tidy (fn_00c2eef4).
   GS_TIDY_DTOR: only the destructor calls it.
   GS_AI: __attribute__((always_inline)) where a large function inlines everything. */
#include "wkc2.h"
/* GS_LIB: the C++ library's own copy (0xb90000-0xbc8000), whose strlen is no builtin. */
#ifdef GS_LIB
#define GS_FN(game, lib) __asm__(lib)
#define GS_ALLOC fn_00bb3384
#define GS_LEN fn_00b93984
extern "C" __SIZE_TYPE__ fn_00b93984(const char*) throw();
#else
#define GS_FN(game, lib) __asm__(game)
#define GS_ALLOC fn_00bc3620
#define GS_LEN strlen
#endif
typedef __SIZE_TYPE__ sz;
#ifdef GS_LIB
extern "C" void* gs_mov(void*, const void*, sz) throw() GS_FN("fn_00bc2ef0", "fn_00b9148c");  /* memmove as a plain function, not the compiler's builtin */
#endif
extern "C" { sz strlen(const char*) GS_FN("fn_00bc2f00", "fn_00b93984"); void* memcpy(void*, const void*, sz) GS_FN("fn_00bc2ee0", "fn_00b90ec8"); void* memmove(void*, const void*, sz) GS_FN("fn_00bc2ef0", "fn_00b9148c"); void* GS_ALLOC(sz, sz); }
void operator delete(void* p) throw() GS_FN("fn_01056574", "fn_00bada68");
struct Xb { void xlen() GS_FN("fn_01056614", "fn_00bb34e4"); void xran() GS_FN("fn_01056604", "fn_00bb392c"); };
template <class E> struct Bs;
template <class E> struct Tr;
template <> struct Tr<char> {
  enum { BUF = 16 };
  static u32 len(const char* s) { return GS_LEN(s); }
  static char* cpy(char* d, const char* s, u32 n) { return (char*)memcpy(d, s, n); }
  static char* mov(char* d, const char* s, u32 n) { return (char*)memmove(d, s, n); }
  static char* set(char* d, u32 n, char c) ;
  static void tidy(Bs<char>* t, bool built, u32 n) throw() GS_FN("fn_00c2eef4", "fn_010579a4");
  static bool grow(Bs<char>* t, u32 n, bool trim) GS_FN("fn_00bdf238", "fn_00bce340");
  static Bs<char>& append(Bs<char>* t, u32 n, char c);
  static Bs<char>& assign(Bs<char>* t, const Bs<char>& s, u32 o, u32 n) GS_FN("fn_00bd78d8", "fn_00bce330");
};
template <class E> struct Al { char al; E* allocate(u32 n) { return (E*)GS_ALLOC(n * sizeof(E), sizeof(E)); } void deallocate(E* p, u32) { ::operator delete(p); } };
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
  GS_AI void copy(u32 n, u32 old) {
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
  GS_AI bool growi(u32 n, bool trim = false) {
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
  Bs& assign_(const Bs& s, u32 o, u32 n);  /* fn_00bd78d8 */
  Bs& assigni(const Bs& s, u32 o, u32 n) {
    if (s.size() < o) ((Xb*)this)->xran();
    u32 k = s.size() - o;
    if (n < k) k = n;
    if (this == &s) erase((u32)(o + k)), erase(0, o);
    else if (growi(k)) { T::cpy(my(), s.my() + o, k); eos(k); }
    return *this;
  }
  GS_AI Bs& assign(const E* q, u32 n) {
    if (inside(q)) return assign(*this, q - my(), n);
    if (GS_GROW(n)) { T::cpy(my(), q, n); eos(n); }
    return *this;
  }
  GS_AI Bs& assign(const E* q) { return assign(q, T::len(q)); }
  GS_AI Bs& asni(const E* q) { u32 n = T::len(q); if (inside(q)) return assign(*this, q - my(), n); if (growi(n)) { T::cpy(my(), q, n); eos(n); } return *this; }
#ifdef GS_LIB
  Bs& asngg(const E* q) { u32 n = T::len(q); if (inside(q)) return assigng(*this, q - my(), n); if (grow(n)) { T::cpy(my(), q, n); eos(n); } return *this; }
#endif
  GS_AI Bs& asng(const E* q) { u32 n = T::len(q); if (inside(q)) return assign(*this, q - my(), n); if (grow(n)) { T::cpy(my(), q, n); eos(n); } return *this; }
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
#ifdef GS_TIDY_CALL
  void tidyo(bool built, u32 n) { T::tidy(this, built, n); }
  Bs(const Bs& s, Inl) { tidy(); assign(s, 0, (u32)-1); }
  Bs(const E* q) __asm__("fn_00c226e0");
  Bs(const Bs& s) { tidyo(false, 0); assign(s, 0, (u32)-1); }
  Bs() { tidyo(false, 0); }
  ~Bs() { tidyo(true, 0); }
#else
  Bs(const Bs& s, Inl) { tidy(); assigni(s, 0, (u32)-1); }
  struct Cpy {}; struct Asn {};
  GS_AS Bs(const Bs& s, Asn) { tidy(); assign(s, 0, (u32)-1); }
#ifdef GS_LIB
  struct Tdy {}; Bs(const Bs& s, Tdy) { T::tidy(this, false, 0); assign(s, 0, (u32)-1); }  /* tidy called, as where GCC had reached its size limit */
  struct Tdi {}; Bs(const Bs& s, Tdi) { T::tidy(this, false, 0); assigng(s, 0, (u32)-1); }  /* and assign inlined, grow called */
  Bs& erasg(u32 off = 0, u32 n = (u32)-1) {
    if (m_n < off) ((Xb*)this)->xran();
    u32 k = m_n - off;
    if (k < n) n = k;
    if (0 < n) { E* a = my() + off; const E* b = my() + off; const E* c = b; c += n; gs_mov(a, c, m_n - off - n); eos(m_n - n); }
    return *this;
  }
  Bs& assigng(const Bs& s, u32 o, u32 n) {
    if (s.size() < o) ((Xb*)this)->xran();
    u32 k = s.size() - o;
    if (n < k) k = n;
    if (this == &s) erasg((u32)(o + k)), erasg(0, o);
    else if (grow(k)) { T::cpy(my(), s.my() + o, k); eos(k); }
    return *this;
  }
#endif
  Bs(const Bs& s, Cpy) { tidy(); u32 k = s.size(); if (this != &s && grow(k)) { T::cpy(my(), s.my(), k); eos(k); } }
  GS_AI Bs(const E* q) { tidy(); assign(q); }
#ifdef GS_LIB
  struct Gri {};   /* the one use whose growth GCC still inlined before it hit its size limit */
  GS_AI Bs(const E* q, Gri) { tidy(); asni(q); }
#endif
  Bs(const Bs& s) { tidy(); assign(s, 0, (u32)-1); }
  Bs() { tidy(); }
#ifdef GS_TIDY_DTOR
  ~Bs() { T::tidy(this, true, 0); }
#else
  ~Bs() { tidy(true); }
#endif
#endif
};
typedef Bs<char> Ss;

namespace std {
struct exception { exception() throw() {} exception(const exception&) throw() {} virtual ~exception() throw(); virtual const char* what() const throw(); };
struct logic_error : exception { Ss _Str; explicit logic_error(const Ss& m) : _Str(m) {} virtual ~logic_error() throw(); virtual const char* what() const throw(); };
struct runtime_error : exception { Ss _Str; explicit runtime_error(const Ss& m) : _Str(m) {} virtual ~runtime_error() throw(); virtual const char* what() const throw(); };
struct length_error : logic_error { explicit length_error(const Ss& m) : logic_error(m) {} virtual ~length_error() throw(); virtual const char* what() const throw(); };
struct out_of_range : logic_error { explicit out_of_range(const Ss& m) : logic_error(m) {} virtual ~out_of_range() throw(); virtual const char* what() const throw(); };
}
#endif
