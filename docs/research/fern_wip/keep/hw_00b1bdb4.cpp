#include "wkc2.h"
extern "C" { u32 fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); void* fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct RB { virtual void k(); int m_4; RB(); static void* operator new(__SIZE_TYPE__ n) { return fn_00b2e000(n); } static void operator delete(void* p, __SIZE_TYPE__ n) { fn_00b2dfdc(p, n); } };
struct Px { u32 a; char* b; Px() { b = 0; a = 0; } void set(const char* s) { if (!s) return; u32 n = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(n, 8); if (!q) return; fn_00bc87a0(q, s); char* o = b; u32 on = a; if (o && on) fn_00b2e380(o, on); b = q; a = n; } };
struct Ar { u32 a, b, c; void i(u32 k) { if (k == 0) a = 0; else if (k == 1) b = 0; else c = 0; } };
struct NB : RB { Px m_8; virtual void k(); NB() {} };
struct NO : NB { virtual void k(); NO() {} };
struct Tx : NO { Ar m_16, m_28, m_40; virtual void k(); Tx() { m_16.i(0); m_16.i(1); m_28.i(0); m_28.i(1); m_40.i(0); m_40.i(1); m_16.i(2); m_40.i(2); m_28.i(2); } };
Tx* f(void*, const char* s) { Tx* t = new Tx; t->m_8.set(s); return t; }
// as ._Z1fPvPKc 00b1bdb4
