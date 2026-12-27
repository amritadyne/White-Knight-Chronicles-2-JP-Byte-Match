exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
V=[]
for px in ('b = 0; a = 0;','a = 0; b = 0;'):
 for ars in ('c = 0; a = 0; b = 0;','a = 0; b = 0; c = 0;'):
  for d in ('if (s) { u32 n = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(n, 8); if (q) { fn_00bc87a0(q, s); if (b && a) fn_00b2e380(b, a); a = n; b = q; } }','if (!s) return; u32 n = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(n, 8); if (!q) return; fn_00bc87a0(q, s); char* o = b; u32 on = a; if (o && on) fn_00b2e380(o, on); a = n; b = q;'):
   for ct in ('Tx() {} };\nTx* f(void*, const char* s) { Tx* t = new Tx; t->m_8.set(s); return t; }','Tx(const char* s) { m_8.set(s); } };\nTx* f(void*, const char* s) { return new Tx(s); }'):
    for pt in ('char* b','void* b'):
     V.append('''#include "wkc2.h"
extern "C" { u32 fn_00bc8710(const char*); void fn_00bc87a0(char*, const char*); void* fn_00b2e4dc(u32, u32); void fn_00b2e380(void*, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); }
struct RB { virtual void k(); int m_4; RB(); static void* operator new(__SIZE_TYPE__ n) { return fn_00b2e000(n); } static void operator delete(void* p, __SIZE_TYPE__ n) { fn_00b2dfdc(p, n); } };
struct Px { u32 a; %s; Px() { %s } void set(const char* s) { %s } };
struct Ar { u32 a, b, c; Ar() { %s } };
struct NB : RB { Px m_8; virtual void k(); NB() {} };
struct Tx : NB { Ar m_16, m_28, m_40; virtual void k(); %s
// as ._Z1fPvPKc 00b1bdb4
'''%(pt,px.replace('XX',''),d,ars,ct))
go('00b1bdb4',V,'u2_00b1bdb4.cpp')
