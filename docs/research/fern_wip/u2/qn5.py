import bat,os,itertools,re
S=os.environ['S']; O=[]
h='''#include "wkc2.h"
#define TRAP __asm__ volatile ("tw 31,1,1")
struct B4 { FT m_0; FT m_1; u16 m_2; char z[36]; };
extern "C" { extern u16 g_0141c698_; }
struct Pq { char a[776]; B4 b[128]; u16 m_5896; u16 m_5898[128]; FT m_6154; u8 m_6155; KT m_6156;
 u16 pop() { POP } B4* at(u32 k) { AT } };
static inline u32 mk(u16 a, u16 b) { return a << 16 | b; }
struct Dd { Pq* p; };
struct Hd { u32 v; void set(u16 a, u16 b) { v = a << 16 | b; } Hd(Dd* p); };
'''
POP=['if (m_5896 == 128) return 0xffff; return m_5898[m_5896++];','if (m_5896 == 128) return 0xffff; u16 r = m_5898[m_5896]; m_5896++; return r;']
AT=['if (k < 128) return &b[k]; return 0;','B4* r = 0; if (k < 128) r = &b[k]; return r;']
BD=['Pq* q = p->p; if (q->m_6154) TRAP; q->m_6156 = q->pop(); if (q->m_6156 == 0xffff) { v = 0; return; } B4* b = q->at(q->m_6156); if (b->m_0) { TRAP; v = 0; return; } b->m_1 = 0; b->m_0 = 1; q->m_6154 = 1; G',
'Pq* q = p->p; if (q->m_6154) TRAP; u16 k = q->pop(); q->m_6156 = k; if (k == 0xffff) { v = 0; return; } B4* b = q->at(q->m_6156); if (b->m_0) { TRAP; v = 0; return; } b->m_1 = 0; b->m_0 = 1; q->m_6154 = 1; G',
'Pq* q = p->p; if (q->m_6154) TRAP; q->m_6156 = q->pop(); if (q->m_6156 == 0xffff) { v = 0; } else { B4* b = q->at(q->m_6156); if (b->m_0) { TRAP; v = 0; } else { b->m_1 = 0; b->m_0 = 1; q->m_6154 = 1; G } }']
G=['u16 g = g_0141c698_; b->m_2 = g; g_0141c698_ = g + 2; v = mk(q->m_6156, g);','u16 g = g_0141c698_; b->m_2 = g; g_0141c698_ += 2; set(q->m_6156, b->m_2);','b->m_2 = g_0141c698_; g_0141c698_ += 2; v = mk(q->m_6156, b->m_2);','b->m_2 = g_0141c698_; v = mk(q->m_6156, g_0141c698_); g_0141c698_ += 2;']
for ft in ('u8','bool'):
 for kt in ('int','u32'):
  for x in itertools.product(POP,AT,BD,G): O.append(h.replace('FT',ft).replace('KT',kt).replace('POP',x[0]).replace('AT }',x[1]+' }')+'Hd::Hd(Dd* p) { %s }\n// as ._ZN2HdC1EP2Dd 00b26604\n'%x[2].replace('G',x[3]) )
O=[o.replace('EXG','') for o in O]
r,D=bat.score('00b26604',O,fl=['-O2']); k=r.index(min(r)); print(sorted(r)[:10]); bat.show('00b26604',D[k],1500); print(O[k][-700:]); open(S+('/keep/hj_%s.cpp' if r[k] else '/gm/u2_%s.cpp')%'00b26604','w').write(O[k])
