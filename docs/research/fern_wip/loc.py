# loc.py: shared locale classes for the C++ library functions 0xbb0000-0xbbc000
import lh
def base(th=1,ai=1,grow='grow',cmpr='m_r < (u32)-1'):
  t=' throw()' if th else ''
  return lh.H(grow,ai)+('''extern "C" { void fn_00b97664(int)%s; void fn_00b975e8(int)%s; void* fn_00bc00b0()%s; void fn_00bb0bc8(void*)%s; char* fn_00bbece4(int, const char*)%s; void fn_00ba0fcc(void*)%s; void* fn_00ba0f5c(void*, sz)%s; }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
struct Lk_X { int k; Lk_X(int i) : k(i) { fn_00b97664(i); } ~Lk_X() { fn_00b975e8(k); } };
struct Fc_X { virtual ~Fc_X() {} u32 m_r; Fc_X(u32 r = 0) : m_r(r) {} void inc() { Lk_X l(0); if (CMP) ++m_r; } Fc_X* dec() { Lk_X l(0); if (0 < m_r && m_r < (u32)-1) --m_r; return m_r == 0 ? this : 0; } };
struct Li_X : Fc_X { Fc_X** m_v; u32 m_n; u32 m_c; bool m_x; Ss m_nm; Li_X(bool x = false) __asm__("fn_00bb1704"); virtual ~Li_X(); static Li_X* init() __asm__("fn_00bb204c"); static void add(Li_X* t, Fc_X* f, sz id); };
struct Lc_X { Li_X* p; Lc_X() __asm__("fn_00bb2374"); Lc_X(const Lc_X& o); ~Lc_X() @D; static Lc_X global(const Lc_X& l); };
'''%((t,)*7)).replace('CMP',cmpr)
