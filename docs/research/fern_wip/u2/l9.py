exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
h='''struct Ms { int a, b, c, d, e, f, g, h, i; }; struct Rq; struct Ev { int m_0, m_4, m_8, m_12, m_16, m_20; int* m_24; void (*m_28)(); int m_32; int m_36[9]; Rq* m_72; }; struct R9 { int v[9]; };
struct Rq { int y[2]; int m_8; int m_12; int z[3]; R9 m_28; }; struct Sb { char z[52]; int m_52; char y[12]; int m_68; }; struct Vt { int z[3]; int (*m_12)(Sb*, Ev*); }; extern "C" { extern const Vt g_013544c4_; void fn_00a5c6e4(); }\n'''
P5=[]
for tl in ('e.m_72 = q; e.m_24 = e.m_36; e.m_28 = fn_00a5c6e4;','e.m_24 = e.m_36; e.m_28 = fn_00a5c6e4; e.m_72 = q;'):
 for at in ('u32','int','u16'):
  for c9 in ('*(R9*)e.m_36 = q->m_28;','for (int k = 0; k < 9; k++) e.m_36[k] = q->m_28.v[k];','memcpy(e.m_36, &q->m_28, 36);'):
   for al in (0,1):
    b='int r = -26; if (q->m_8 == 0) { Ev e; %s e.m_0 = m.a; e.m_4 = m.b; e.m_8 = m.c; e.m_12 = m.d; e.m_16 = m.e; e.m_20 = m.f; e.m_32 = m.i; %s %s r = g_013544c4_.m_12(s, &e); ((int*)q)[13] = s->m_68; q->m_8 = s->m_68; } return r;'%('Ms m = stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12);' if al==0 else 'Ms m; m = stub_00a5e5c4(0, 0, a, b, -1, 1 << q->m_12);',c9,tl)
    P5.append(('extern "C" void* memcpy(void*, const void*, unsigned int);\n'+h+'static Ms __attribute__((noinline)) stub_00a5e5c4(int, int, int, int, u32, %s) { Ms r; __asm__ volatile ("" : "=m"(r) : : "memory"); return r; }\n'%at,b))
go('00a5c228','Rq* q, Sb* s, int a, int b','P2RqP2Sbii',P5,'int',900)
