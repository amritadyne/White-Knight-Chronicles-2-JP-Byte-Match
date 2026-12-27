import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/b1.py').read().split("W='if (n &&")[0])
D='struct Bu { u16 m_0; u8 m_2, m_3; short m_4, m_6; u32 m_8; u32 m_12; u32 m_16; int m_20; };\n#define B(x) ((Bu*)(x))\nstatic Bu* __attribute__((noinline)) stub_00a7b1f4(Bu*) { Bu* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }\n'
def T(pre,cond_first,body,post):
    return [pre+' for (u32 q = p->m_16; q; q = B(q)->m_12) { '+body+' } '+post,
            pre+' u32 q = p->m_16; while (q) { '+body.replace('continue;','goto nx;')+(' nx: ' if 'continue' in body else ' ')+'q = B(q)->m_12; } '+post,
            pre+' u32 q; Bu* b; for (q = p->m_16; q; q = b->m_12) { b = B(q); '+body.replace('B(q)','b')+' } '+post,
            pre+' Bu* b = B(p->m_16); while (b) { '+body.replace('B(q)','b').replace('continue;','goto nx;')+(' nx: ' if 'continue' in body else ' ')+'b = B(b->m_12); } '+post]
G('00a7b280',D,'Bu* f(Bu* p)','_Z1fP2Bu',T('if (p->m_0 == 0x300) return p;',0,'Bu* r = f(B(q)); if (r != 0) return r;','return 0;'))
G('00a7b280',D,'u32 f(Bu* p)','_Z1fP2Bu',T('if (p->m_0 == 0x300) return (u32)p;',0,'u32 r = f(B(q)); if (r != 0) return r;','return 0;'))
O=[]
c1='(p->m_0 == 768 || p->m_0 == 769)'
for x in ['if (B(q)->m_4 <= B(q)->m_6) continue; if (B(q)->m_2 != 0 && B(q)->m_4 > B(q)->m_6 && C) continue; if (stub_00a7b1f4(B(q))) return B(q); if (B(q)->m_16) { Bu* r = f(B(q)); if (r) return r; }',
          'if (B(q)->m_4 > B(q)->m_6) { if (B(q)->m_2 == 0 || B(q)->m_4 <= B(q)->m_6 || !C) { if (stub_00a7b1f4(B(q))) return B(q); if (B(q)->m_16) { Bu* r = f(B(q)); if (r) return r; } } }']:
    O+=T('',0,x.replace('C',c1),'return 0;')
G('00a7b3ac',D,'Bu* f(Bu* p)','_Z1fP2Bu',O)
O=[]
for a in ['int t = c->m_20; for (Bu* q = B(c->m_12); q; q = B(q->m_12)) { int u = q->m_20; q->m_20 = t; t = u; } B(p->m_16)->m_20 = t;','Bu* q = c; int t = q->m_20; while (q->m_12) { q = B(q->m_12); int u = q->m_20; q->m_20 = t; t = u; } c->m_20 = t;','int t = c->m_20; for (Bu* q = c; q->m_12; q = B(q->m_12)) { int u = B(q->m_12)->m_20; B(q->m_12)->m_20 = t; t = u; } B(p->m_16)->m_20 = t;','int t = c->m_20; u32 q = c->m_12; while (q) { int u = B(q)->m_20; B(q)->m_20 = t; t = u; q = B(q)->m_12; } B(p->m_16)->m_20 = t;']:
    O+=T('if (p->m_0 == 768 && p->m_16) { Bu* c = B(p->m_16); '+a+' }',0,'f(B(q));','')
G('00a7b49c',D,'void f(Bu* p)','_Z1fP2Bu',O)
