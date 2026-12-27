exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
T='#define TRAP __asm__ volatile ("tw 31,1,1")\n'
O=[]
h=T+'''struct Bl { u8 m_0; u8 m_1; u16 m_2; char z[28]; }; struct B4 { u8 m_0; u8 m_1; u16 m_2; char z[36]; };
struct Pl { char a[776]; B4 b[128]; u16 m_5896_; u16 m_5898[128]; char q[0]; };
struct Px { char a[776]; char b[5120]; u16 m_5896; u16 m_5898[128]; u8 m_6154; u8 m_6155; int m_6156; };
extern "C" { extern u16 g_0141c698_[]; }
struct Hd { u32 p; };
'''
print(5898+256)
O=[]
h=T+'''struct B4 { u8 m_0; u8 m_1; u16 m_2; char z[36]; };
struct Pl { char a[776]; B4 b[128]; u16 m_5896; u16 m_5898[128]; u8 m_6154; u8 m_6155; u16 m_6156h; u16 m_6158; }; union Pq { struct { char a[776]; B4 b[128]; u16 m_5896; u16 m_5898[128]; u8 m_6154; u8 m_6155; int m_6156; }; struct { char z[6158]; u16 m_6158; }; };
struct Dd { Pq* p; }; extern "C" { extern u16 g_0141c698_; }
struct Hd { u32 v; Hd(u32 x) : v(x) {} Hd(const Hd& o) : v(o.v) {} };
'''
for a in ('''Pq* q = p->p; if (q->m_6154) TRAP; if ((u16)q->m_5896 == 128) { q->m_6156 = 0xffff; return Hd(0); } int k = q->m_5898[q->m_5896++]; q->m_6156 = k; B4* b = 0; if (k == 0xffff) return Hd(0); if (k <= 127) b = &q->b[k]; if (b->m_0) { TRAP; return Hd(0); } b->m_1 = 0; b->m_0 = 1; q->m_6154 = 1; u16 g = g_0141c698_; b->m_2 = g; g_0141c698_ = g + 2; return Hd(q->m_6158 << 16 | g);''',
'''Pq* q = p->p; if (q->m_6154) TRAP; if (q->m_5896 == 128) { q->m_6156 = 0xffff; return Hd(0); } u16 k = q->m_5898[q->m_5896]; q->m_5896++; q->m_6156 = k; if (k == 0xffff) return Hd(0); B4* b = k < 128 ? &q->b[k] : 0; if (b->m_0) { TRAP; return Hd(0); } b->m_1 = 0; b->m_0 = 1; b->m_2 = g_0141c698_; q->m_6154 = 1; u32 r = q->m_6158 << 16 | g_0141c698_; g_0141c698_ += 2; return Hd(r);'''):
  O.append((h,a)); O.append((h.replace('u16 m_5896; u16 m_5898[128]; u8 m_6154; u8 m_6155; int','volatile u16 m_5896; volatile u16 m_5898[128]; u8 m_6154; u8 m_6155; int'),a))
A('00b26604','Dd* p','P2Dd',O,'Hd',900)
