from rp1 import *
import re
s=open('/home/user/land/src/game/x2_00ab8dc0.cpp').read().replace('_00ab8dc0','').replace('extern "C" void stub_any();\n','')
H='''#include "wkc2.h"
struct Al { virtual void* v0(void*, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; }; extern Ap g_0141c5d8_; extern u8 g_0141c61c_;
struct stub_RB { stub_RB(int) __attribute__((noinline)); virtual ~stub_RB(); void nm(const char*) __attribute__((noinline)); };
struct Sq; extern "C" { void* fn_00ad404c(u32, u32, void*); int fn_00aca6b4(void*, u64); void fn_00adfefc(void*); }
struct RC : stub_RB { u32 z[70]; u32 m_284; u32 y[65]; void* m_548; void* m_552; u32 x; char m_560[40]; void* m_600; void* m_604; RC(int); virtual ~RC(); };
stub_RB::stub_RB(int) { __asm__ volatile ("" : : : "memory"); }
__attribute__((noinline)) stub_RB::~stub_RB() { __asm__ volatile ("" : : : "memory"); }
void stub_RB::nm(const char*) { __asm__ volatile ("" : : : "memory"); }
#define L(x) __builtin_expect((x) != 0, 1)
'''
V=[]
for w in ('','if (!g_0141c61c_) nm("Scheduler cache"); fn_00adfefc(m_560);'):
 for mm in ('fn_00adfefc(m_560);',):
  b='if (L(m_600)) { g_0141c5d8_.m_8->v4(m_600, 0x100d010c, 0, 0); m_600 = 0; } if (L(m_604)) { g_0141c5d8_.m_8->v4(m_604, 0x100d010c, 0, 0); m_604 = 0; } if (L(m_552)) { fn_00aca6b4(fn_00ad404c(m_284, 0, m_552), 0); m_552 = 0; } if (L(m_548)) { fn_00aca6b4(fn_00ad404c(m_284, 0, m_548), 0); m_548 = 0; } if (!g_0141c61c_) nm("Scheduler cache");'+(' fn_00adfefc(m_560);' if w else '')
  h=H if w else H.replace('char m_560[40];','struct Mx { char c[40]; ~Mx() { fn_00adfefc(this); } } m_560;')
  V.append(h+'RC::~RC() { %s }\n// as ._ZN2RCD1Ev 00abb1ec\n// as ._ZN2RCD2Ev 00abb3ac\n'%b)
for fl in (['-O2'],['-O2','-fno-exceptions']): go('00abb1ec',V,fl,'u2' if len(fl)==1 else 'x2')
