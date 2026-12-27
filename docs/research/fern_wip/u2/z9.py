exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
B=DL+SY+'''struct Mt { int m_0, z; s64 m_8, m_16, m_24; }; struct Gs { u32 m_0; char z[300]; Mt m_304; }; struct At { int a, b; u8 c; }; struct A2 { int a, b, c, d; s64 e; int f; int g; u8 n[8]; }; struct A3 { int a, b; s64 c; u8 n[8]; };
'''
t=B+'''struct Sw { u32 m_0, m_4; int m_8, m_12; };
'''+stub('void','stub_00a905b8','Sw*')
e1=EE('sgxps3ps3.c',316,"can't allocate semaphore buffer\\n"); e2=EE('sgxps3ps3.c',326,'failed to create semaphore mutex (%X)\\n','r'); e3=EE('sgxps3ps3.c',334,'failed to create semaphore condition (%X)\\n','r')
O=[]
A='struct Ma { int p, r, s, ad; s64 key; int fl; int pad; char n[8]; }; struct Ca { int p, fl; s64 key; char n[8]; };\n'
for o1 in ('a.p = 2; a.r = 32; a.s = 512; a.ad = 8192; a.key = 0; a.fl = 0; a.n[0] = 0;','a.r = 32; a.ad = 8192; a.n[0] = 0; a.p = 2; a.s = 512; a.key = 0; a.fl = 0;','a.n[0] = 0; a.p = 2; a.r = 32; a.s = 512; a.ad = 8192; a.key = 0; a.fl = 0;','a.r = 32; a.ad = 8192; a.n[0] = 0; a.p = 2; a.s = 512; a.fl = 0;','a.p = 2; a.r = 32; a.s = 512; a.ad = 8192; a.fl = 0; a.n[0] = 0;'):
 for rt in ('Sw*','int'):
  t2=t+A+'extern "C" %s fn_00aa6780(int, int);\n'%rt
  for c in ('if (mx <= 0 || mx < n) { stub_00a905b8(0); return 0; } Sw* s = (Sw*)fn_00aa6780(16, 1); if (!s) { %s stub_00a905b8(0); return 0; } '%e1,'Sw* s = 0; if (mx > 0 && mx >= n) { s = (Sw*)fn_00aa6780(16, 1); if (!s) { %s } else { '%e1):
   D0='Ma a; %s int r = sy2(100, (u32)&s->m_0, (u32)&a); if (r) { E2 F } Ca c; c.p = 512; c.fl = 0; CK c.n[0] = 0; r = SY3; if (r) { E3 F } s->m_8 = n; s->m_12 = mx; return s;'%o1
   for ck in ('c.key = 0;','@c.p = 512; c.fl = 0; c.n[0] = 0; c.key = 0;','@c.p = 512; c.n[0] = 0; c.fl = 0; c.key = 0;','@c.n[0] = 0; c.p = 512; c.fl = 0; c.key = 0;','@c.p = 512; c.key = 0; c.fl = 0; c.n[0] = 0;','@c.n[0] = 0; c.p = 512; c.key = 0; c.fl = 0;','@c.fl = 0; c.p = 512; c.key = 0; c.n[0] = 0;'):
    d=D0.replace('CK',ck) if ck[0] != '@' else D0.replace('c.p = 512; c.fl = 0; CK c.n[0] = 0;',ck[1:]); d=d.replace('E2',e2).replace('E3',e3)
    if 'Sw* s = 0' in c: d=d.replace(' F }',' goto x; }')+' } } x: stub_00a905b8(s); return 0;'; 
    else: d=d.replace(' F }',' stub_00a905b8(s); return 0; }')
    O.append((t2,c+d))
sy3='static inline s64 sy3(u32 k, u64 a, u64 b, u64 c) { register u64 r3 __asm__("3") = a; register u64 r4 __asm__("4") = b; register u64 r5 __asm__("5") = c; register u64 r11 __asm__("11") = k; __asm__ volatile ("sc" : "+r"(r3), "+r"(r4), "+r"(r5), "+r"(r11) : : "r0", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }\n'
O=[(h+sy3,b.replace('SY3','sy3(105, (u32)&s->m_4, s->m_0, (u32)&c)')) for h,b in O]
G('00a907cc','int z, int n, int mx','iii',O,'Sw*',w=1400)
sc,D=bat.score('00a907cc',['#include "wkc2.h"\n'+h+'Sw* f(int z, int n, int mx) { %s }\n// as ._Z1fiii 00a907cc\n'%b for h,b in O]); print(sc)
