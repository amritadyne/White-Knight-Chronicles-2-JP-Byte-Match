#include "wkc2.h"
#include "wkc2_xstring.h"
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) throw() __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
extern "C" void fn_00bb0aa8(void* f);
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234");
  void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } void reg() { fn_00bb0aa8(this); } };
extern "C" Fb* fn_00bb0b1c(const void* l, u32 id);
extern u32 idcnt;
struct Id { u32 id; operator u32() { if (id == 0) { Lk l(0); if (id == 0) id = ++idcnt; } return id; } };
struct B0 : Fb { B0(u32 r) : Fb(r) {} virtual ~B0() {} };
struct Mp_0104ab2c : B0 { int x[8]; char m_40; int y[2]; void in(const Li& l) __asm__("fn_0104a720"); Mp_0104ab2c(u32 r, bool i); virtual ~Mp_0104ab2c(); };
Mp_0104ab2c::Mp_0104ab2c(u32 r, bool i) : B0(r), m_40(i) { Li l("C"); in(l); }
