exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
T='#define TRAP __asm__ volatile ("tw 31,1,1")\n'
O=[]
h=T+'''struct B4 { u8 m_0; u8 m_1; u16 m_2; char z[36]; };
struct Pq { char a[776]; B4 b[128]; u16 m_5896; u16 m_5898[128]; u8 m_6154; u8 m_6155; KT m_6156;
 u16 pop() { POP } B4* at(u32 k) { AT } bool in() { return m_6154; } };
struct Dd { Pq* p; }; extern "C" { extern u16 g_0141c698_; }

'''
POP=['if (m_5896 == 128) return 0xffff; return m_5898[m_5896++];','if (m_5896 == 128) return 0xffff; u16 r = m_5898[m_5896]; m_5896++; return r;','return m_5896 == 128 ? 0xffff : m_5898[m_5896++];']
AT=['if (k < 128) return &b[k]; return 0;','return k < 128 ? &b[k] : 0;']
BD=['Pq* q = p->p; if (q->m_6154) TRAP; u32 k = q->pop(); q->m_6156 = k; if (k == 0xffff) return Hd(); B4* b = q->at(k); if (b->m_0) { TRAP; return Hd(); } b->m_0 = 1; b->m_1 = 0; b->m_2 = g_0141c698_; q->m_6154 = 1; u32 r = q->m_6156 << 16 | g_0141c698_; g_0141c698_ += 2; return Hd(r);',
'Pq* q = p->p; if (q->m_6154) TRAP; q->m_6156 = q->pop(); if (q->m_6156 == 0xffff) return Hd(); B4* b = q->at(q->m_6156); if (b->m_0) { TRAP; return Hd(); } b->m_0 = 1; b->m_1 = 0; q->m_6154 = 1; u16 g = g_0141c698_; b->m_2 = g; g_0141c698_ = g + 2; return Hd(q->m_6156 << 16 | g);',
'Pq* q = p->p; if (q->m_6154) TRAP; u16 k = q->pop(); q->m_6156 = k; if (k == 0xffff) return Hd(); B4* b = q->at(k); if (b->m_0) { TRAP; return Hd(); } b->m_0 = 1; b->m_1 = 0; q->m_6154 = 1; u16 g = g_0141c698_; b->m_2 = g; g_0141c698_ += 2; return Hd(q->m_6156 << 16 | g);']
for kt in ('u32','int'):
 for x in itertools.product(POP,AT,BD):
  hh=h.replace('KT',kt).replace('POP',x[0]).replace('AT }',x[1]+' }')
  for sh in ('q->m_6156 << 16','(u32)(u16)q->m_6156 << 16'):
   for m in (0,):
    b=x[2].replace('q->m_6156 << 16',sh)
    if m==0: b=b.replace('return Hd();','{ *o = 0; return; }').replace('return Hd(','*o = (')
    elif m==1:
      b='u32 r_ = 0; '+b.replace('return Hd();','goto e;').replace('return Hd(','r_ = (').replace('{ goto e; }','goto e;')+' e: *o = r_;'
      b=b.replace('if (q->m','if (q->m')
      # declare before gotos
    else: b='*o = g_(p);'; 
    if m==2: hh2=hh+'static inline u32 g_(Dd* p) { '+x[2].replace('q->m_6156 << 16',sh).replace('Hd()','0').replace('Hd(','(')+' }\n'; O.append((hh2,b))
    else: O.append((hh,b))

import collections
A('00b26604','u32* o, Dd* p','PjP2Dd',O,'void',900)
