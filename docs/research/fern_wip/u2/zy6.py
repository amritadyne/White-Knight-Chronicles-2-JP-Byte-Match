exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='''struct P76 { %s };
struct Ft { int z[29]; int (*m_116)(P76*, u32); int y[24]; int m_216, m_220, m_224; int x[2]; int m_236, m_240; }; struct Hh { char z[164]; int m_164; };
extern "C" { extern int g_01531688_; extern Ft* g_01531668_[]; extern Hh* g_01534420_[]; extern int g_014313c0_[]; int fn_00a2ff70(); int fn_00a2fed8(); int fn_00a34164(); }
'''+stub('int','stub_00a2e6f8','%s')
F=' '.join('int m_%d;'%i for i in range(0,60,4))+' void* m_60; void* m_64; void* m_68; int m_72;'
F=F.replace('int m_44;','void* m_44;')
for at in ('u32','int'):
 for ms in ('__builtin_memset(&s, 0, sizeof(s));','__builtin_memset(&s, 0, 76);'):
  for g in ('extern int g_01531688_','extern int g_01531688_[]'):
   for q in ('s.m_44 = g_01534420_[0] ? &g_01534420_[0]->m_164 : 0;',):
    H=h%(F,at)
    H=H.replace('extern int g_01531688_;',g+';'); G1='g_01531688_[0]' if '[' in g else 'g_01531688_'
    for w in (0,1):
     fl='s.m_0 = p->m_216; s.m_24 = p->m_220; s.m_4 = 256; s.m_12 = 8192; s.m_16 = 8192; s.m_28 = p->m_224; s.m_8 = 1402; s.m_20 = 30; s.m_52 = 65535; s.m_56 = 0; s.m_36 = p->m_236; s.m_32 = p->m_240; %s s.m_48 = 0; s.m_60 = (void*)fn_00a34164; s.m_64 = (void*)fn_00a2fed8; s.m_68 = (void*)fn_00a2ff70;'%q
     b='if (%s) return 0; Ft* p = g_01531668_[0]; if (!p) return 0; P76 s; %s %s int r = stub_00a2e6f8(p->m_116(&s, g_014313c0_[0] + 8)); if (r == 0) %s = 1; return r;'%(G1,ms,fl,G1)
     if w: b=b.replace('p->','g_01531668_[0]->')
     O.append((H,b))
A('00a30ed8','','v',O,'u32',1500)
O=[]
h='''struct Q12 { char z[12]; int m_12, m_16, m_20, m_24, m_28; }; struct Cx { char z[1024]; Q12* m_1024; int m_1028; char y[52]; int m_1084, m_1088; };
struct Hd { u8 a, b; u16 c, d, e; int f, g; }; struct P76 { Cx* m_0; u8 m_4; int m_8; int m_12[10]; int m_52, m_56, m_60, m_64, m_68; Hd* m_72; }; struct Bu { char z[48]; } ;
'''+stub('int','stub_00a2f928','int')+stub('int','stub_00a2e30c','Cx*, int*')+stub('int','stub_00a343e4','P76*, Bu*, int')
for o1 in (0,1):
 for d in ('Hd h; Bu u; P76 s;','P76 s; Bu u; Hd h;','P76 s; Hd h; Bu u;'):
  for cn in ('if (c->m_1028 == 256) return; Q12* q = c->m_1024; if (!q) return;','if (c->m_1028 != 256 && c->m_1024) { Q12* q = c->m_1024;'):
    k='h.a = q->m_12; h.b = stub_00a2f928(c->m_1028); h.c = q->m_16; h.d = q->m_20; h.e = b; h.f = q->m_28; h.g = c->m_1088;'
    if o1: k='h.b = stub_00a2f928(c->m_1028); h.a = q->m_12; h.c = q->m_16; h.d = q->m_20; h.e = b; h.f = q->m_28; h.g = c->m_1088;'
    O.append((h,cn+' '+d+' '+k+' __builtin_memset(&s, 0, 76); s.m_0 = c; s.m_4 = 80; s.m_8 = 22; s.m_12[0] = a; s.m_52 = c->m_1084; s.m_56 = 16; s.m_72 = &h; if (a == -1) stub_00a2e30c(c, s.m_12); stub_00a343e4(&s, &u, 0);'+(' }' if '{ Q' in cn else '')))
A('00a376f0','Cx* c, int a, int b','P2Cxii',O,'void',1500)
