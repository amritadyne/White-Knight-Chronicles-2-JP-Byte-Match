#include "wkc2.h"
extern "C" u32 fn_00bbfd74(const u16* s); extern "C" u16* fn_00bbffc0(u16* d, const u16* s, u32 n);
struct Ws { char al; union { u16 b[8]; u16* p; } u; u32 m_n, m_r;
  Ws& asg(const Ws& s, u32 o, u32 n) __asm__("fn_0102d400"); bool grow(u32 n, bool t = false) __asm__("fn_0102c820");
  u16* my() { return 8 <= m_r ? u.p : u.b; } const u16* my() const { return 8 <= m_r ? u.p : u.b; }
  bool inside(const u16* q) { if (q < my() || my() + m_n <= q) return false; else return true; }
  static void as(u16& a, const u16& b) { a = b; }
  void eos(u32 n) { as(my()[m_n = n], u16()); }
  void tidy() { m_r = 7; eos(0); }
  Ws& assign(const u16* q, u32 n) { if (inside(q)) return asg(*this, q - my(), n); if (grow(n)) { fn_00bbffc0(my(), q, n); eos(n); } return *this; }
  Ws& assign(const u16* q) { return assign(q, fn_00bbfd74(q)); }
  Ws(const u16* q) { tidy(); assign(q); } ~Ws(); Ws(const Ws& o); };
struct S_0102d790 { char p[20]; const u16* m; };
extern "C" Ws fn_0102d790(const S_0102d790* s) { return Ws(s->m); }
struct S_01033670 { char p[20]; const u16* m; };
extern "C" Ws fn_01033670(const S_01033670* s) { return Ws(s->m); }
struct S_01033a64 { char p[16]; const u16* m; };
extern "C" Ws fn_01033a64(const S_01033a64* s) { return Ws(s->m); }
struct S_01033c14 { char p[16]; const u16* m; };
extern "C" Ws fn_01033c14(const S_01033c14* s) { return Ws(s->m); }
struct S_01033dc4 { char p[24]; const u16* m; };
extern "C" Ws fn_01033dc4(const S_01033dc4* s) { return Ws(s->m); }
