#include "wkc2.h"
#define TRAP __asm__ volatile ("tw 31,1,1")
struct B4 { bool m_0; bool m_1; u16 m_2; char z[36]; };
extern "C" { extern u16 g_0141c698_; }
struct Pq { char a[776]; B4 b[128]; u16 m_5896; u16 m_5898[128]; bool m_6154; u8 m_6155; int m_6156;
 u16 pop() { if (m_5896 != 128) return m_5898[m_5896++]; return 0xffff; } void po() { m_6156 = pop(); } B4* at(u32 k) { if (k < 128) return &b[k]; return 0; } };
static inline u32 mk(u16 a, u16 b) { return a << 16 | b; }
struct Dd { Pq* p; };
struct Hd { u32 v; void clr() { v = 0; } void set(u16 a, u16 b) { v = a << 16 | b; } Hd(Dd* p); };
Hd::Hd(Dd* p) { Pq* q = p->p; if (q->m_6154) TRAP; q->m_6156 = q->pop(); if (q->m_6156 == 0xffff) { v = 0; return; } B4* b = q->at(q->m_6156); if (b->m_0) { TRAP; v = 0; return; } b->m_1 = 0; b->m_0 = 1; q->m_6154 = 1; u16 g = g_0141c698_; b->m_2 = g; g_0141c698_ = g + 2; v = mk(q->m_6156, g); }
// as ._ZN2HdC1EP2Dd 00b26604
