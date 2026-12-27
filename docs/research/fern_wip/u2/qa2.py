from alt import *
import bat
h='#include "wkc2.h"\n'+open(S+'/u2/qa.h').read().replace('u8 m_16; u32 m_20; };','u8 m_16; u32 m_20; ~Bq() { if (m_16) fn_00b2e380(m_4, m_20); } };').replace('u32 m_100; };','u32 m_100; ~Fq(); };').replace('extern "C" {','struct Mu; struct Cv; extern "C" {')
i=h.index('struct Mu; struct Cv;'); ln=h[i:]; h=h[:i]; h=h.replace('struct Es','struct Mu; struct Cv; '+ln[len('struct Mu; struct Cv; '):].strip()+'\nstruct Es',1)
SC='static inline int sy1(u32 k, u64 a) { register u64 r3 __asm__("3") = a; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r4", "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return (int)r3; }\n'
V=[]
for t in ('','throw() '):
  for e in ('int r = fn_0105b1c8(&m_56); if (r) fn_00bcc1d0("sys_lwmutex_destroy failed: %d\\n", r);','int r = fn_0105b1c8(&m_56); if (r != 0) { fn_00bcc1d0("sys_lwmutex_destroy failed: %d\\n", r); }'):
    V.append(h+SC+'Fq::~Fq() { sy1(91, m_100); fn_0105af48(&m_80); fn_0105af48(&m_88); fn_0105b1c8(&m_32); %s }\n// as ._ZN2FqD2Ev 00b33b98\n// as ._ZN2FqD1Ev 00b33c7c\n'%e)
run('00b33b98',V,900)
