// flags: -O2
#define GS_TIDY_CALL
#ifndef WKC2_GSTRING_H
#define WKC2_GSTRING_H
#ifndef GS_GROW
#define GS_GROW growi
#endif
#ifndef GS_AI
#define GS_AI
#endif
/* The game's std::string (basic_string<char> of the SDK's C++ library) and the
   library's exceptions, as the code at 0xbd0000-0xc12000 uses them ("// flags: -O2").
   GS_GROW: growi (growth inlined) or grow (call of fn_00bdf238) in assign.
   GS_TIDY_CALL: constructors and the destructor call _Tidy (fn_00c2eef4).
   GS_AI: __attribute__((always_inline)) where a large function inlines everything. */
#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { sz strlen(const char*) __asm__("fn_00bc2f00"); void* memcpy(void*, const void*, sz) __asm__("fn_00bc2ee0"); void* memmove(void*, const void*, sz) __asm__("fn_00bc2ef0"); void* fn_00bc3620(sz, sz); }
void operator delete(void* p) throw() __asm__("fn_01056574");
struct Xb { void xlen() __asm__("fn_01056614"); void xran() __asm__("fn_01056604"); };
template <class E> struct Bs;
template <class E> struct Tr;
template <> struct Tr<char> {
  enum { BUF = 16 };
  static u32 len(const char* s) { return strlen(s); }
  static char* cpy(char* d, const char* s, u32 n) { return (char*)memcpy(d, s, n); }
  static char* mov(char* d, const char* s, u32 n) { return (char*)memmove(d, s, n); }
  static char* set(char* d, u32 n, char c) ;
  static void tidy(Bs<char>* t, bool built, u32 n) throw() __asm__("fn_00c2eef4");
  static bool grow(Bs<char>* t, u32 n, bool trim) __asm__("fn_00bdf238");
  static Bs<char>& append(Bs<char>* t, u32 n, char c);
  static Bs<char>& assign(Bs<char>* t, const Bs<char>& s, u32 o, u32 n) __asm__("fn_00bd78d8");
};
template <class E> struct Al { char al; E* allocate(u32 n) { return (E*)fn_00bc3620(n * sizeof(E), sizeof(E)); } void deallocate(E* p, u32) { ::operator delete(p); } };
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
  GS_AI Bs(const E* q) { tidy(); assign(q); }
  Bs(const Bs& s) { tidy(); assign(s, 0, (u32)-1); }
  Bs() { tidy(); }
  ~Bs() { tidy(true); }
#endif
};
typedef Bs<char> Ss;

namespace std {
struct exception { exception() throw() {} exception(const exception&) throw() {} virtual ~exception() throw(); virtual const char* what() const throw(); };
struct logic_error : exception { Ss _Str; explicit logic_error(const Ss& m) : _Str(m) {} virtual ~logic_error() throw(); virtual const char* what() const throw(); };
struct length_error : logic_error { explicit length_error(const Ss& m) : logic_error(m) {} virtual ~length_error() throw(); virtual const char* what() const throw(); };
struct out_of_range : logic_error { explicit out_of_range(const Ss& m) : logic_error(m) {} virtual ~out_of_range() throw(); virtual const char* what() const throw(); };
}
#endif

#define GV_AI __attribute__((always_inline))
void operator delete(void* p, void* q) throw() __asm__("fn_00bc39d0");
inline void* operator new(sz, void* p) throw() { return p; }
template <class T> struct Vec {
    int al;
    T *f, *l, *e;
    static T* allocate(u32 n) { return (T*)fn_00bc3620(n * sizeof(T), __alignof__(T)); }
    static void deallocate(T* p, u32) { ::operator delete(p); }

    static void destroy1(void* p) { ((T*)p)->~T(); }
    static void destroyi(void* p) { ((T*)p)->tidy(true); }
    static void destroy(T* a, T* b) { for (; a != b; ++a) destroy1(a); }
    static void destroyn(T* a, T* b) { T* q = a; for (; q != b; ++q) destroyi(q); }
    u32 size() const { if (f == 0) return 0; return l - f; }
    u32 capacity() const { if (f == 0) return 0; return e - f; }
    struct It { union { T* p; u32 u; }; It(T* q) { p = q; } };
    struct Itc { union { const T* p; u32 u; }; Itc(const T* q) { p = q; } };
    static void construct(T* p, const T& v) { const T* q = p; new ((void*)q) T(v); }
    GV_AI static T* ucopy(It a, It b, T* d)
    {  T* nx = d; try { for (; a.p != b.p; ++d, ++a.p) construct(d, *a.p); } catch (...) { for (; nx != d; ++nx) destroy1(nx); throw; } return d; }
    T* begin_() { return f; } T* end_() { return l; } GV_AI static T* ucopyw(T* a, T* b, T* d) { return ucopy(a, b, d); }
    void clear() { T* a = f; T* b = l; if (a != b) { destroy(a, b); l = a; } }
    void reserve(u32 n)
    {
        if (capacity() < n) {
            void* nv_ = allocate(n); T* nv = (T*)nv_;
            try { ucopy(f, l, nv); }
            catch (...) { deallocate(nv, n); throw; }
            u32 k; k = size();
            if (f) { T* const b = l; destroyn(f, b); deallocate(f, e - f); }
            e = nv + n; l = nv + k; f = nv;
        }
    }
};
struct Own { int a[5]; Vec<Ss> v; };
extern "C" void fn_00c3128c(Own* o) { o->v.clear(); o->v.reserve(64); }
