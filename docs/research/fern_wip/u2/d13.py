exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
for tb in ('struct Tb { float t[4][128]; float d[16]; float s[16]; }; extern "C" { extern const Tb g_011bd1b0_; }\n',):
 for al in ('static inline int al(float t) { return ((int)t + 7) & ~7; }\n','static inline int al(float t) { int v = (int)t; return (v + 7) & ~7; }\n'):
  for a0 in ('u32 am = a1 >> 15; float t = T.t[(am ^ 1) * 2][(a1 >> 8) & 127];','int am = a1 >> 15; float t = T.t[(am ^ 1) << 1][(a1 >> 8) & 127];','int am = (a1 >> 15) & 1; float t = T.t[am ? 0 : 2][(a1 >> 8) & 127];'):
   for m1 in ('u32 md = a2 >> 13;','int md = a2 >> 13;'):
    for v in ('float v = T.t[(a2 >> 14) & 3][(a2 >> 6) & 127];','float v = T.t[md >> 1][(a2 >> 6) & 127];','float v = T.t[(md >> 1) & 3][(a2 >> 6) & 127];'):
     for x in ('if (md == 2 || md == 6) { e->m_0 = al(v * (s * 48000.0f)); e->m_4 = 0; } else { e->m_0 = al(v * ((1.0f - s) * 48000.0f)); e->m_4 = 4096; }',):
      for y in ('if (md == 4) e->m_6 = 1; else if (md == 6) e->m_6 = 4; else e->m_6 = 0;','switch (md) { case 4: e->m_6 = 1; break; case 6: e->m_6 = 4; break; default: e->m_6 = 0; }','e->m_6 = md == 4 ? 1 : md == 6 ? 4 : 0;'):
       for n in ('++','='):
        N1,N2='n++;' ,'n++;'
        b='int n = 0; if (a1 | a2) { '+a0+' if (e) { e->m_0 = al(t * 48000.0f); e->m_4 = 4096; e->m_6 = am; e++; } '+(N1 if n=='++' else 'n = 1;')+' float d = T.d[(a1 >> 4) & 15]; float s = T.s[a1 & 15]; if (d != 0.0f && s != 1.0f) { if (e) { e->m_0 = al(d * 48000.0f); e->m_4 = (int)(s * 4096.0f); e->m_6 = 4; e++; } '+(N2 if n=='++' else 'n = 2;')+' } '+m1+' '+v+' if (v != 0.0f) { if (e) { '+x+' '+y+' } n++; } } return n;'
        O.append((tb+'struct Ev { int m_0; s16 m_4, m_6; };\n'+al,b.replace('T.','g_011bd1b0_.')))

D=[]
for h,b in O:
 for q in ('const ',''):
  D.append((h.replace('struct Tb { float t[4][128]; float d[16]; float s[16]; }; extern "C" { extern const Tb g_011bd1b0_; }','extern "C" { extern %sfloat g_011bd1b0_[4][128]; extern %sfloat g_011bd9b0_[16]; extern %sfloat g_011bd9f0_[16]; } %sfloat g_011bd1b0_[4][128] = {{1}}; %sfloat g_011bd9b0_[16] = {1}; %sfloat g_011bd9f0_[16] = {1};'%((q,)*6)),b.replace('g_011bd1b0_.t','g_011bd1b0_').replace('g_011bd1b0_.d','g_011bd9b0_').replace('g_011bd1b0_.s','g_011bd9f0_')))
D=D[:96]
L=[]
for h,b in D[::2]+D[1:24:2]:
 L.append((h,b.replace('if (a1 | a2) {','if ((u16)(a1_ | a2_)) { u16 a1 = a1_, a2 = a2_;')))
 L.append((h,b.replace('if (a1 | a2) {','if ((a1_ | a2_) & 0xffff) { u16 a1 = a1_, a2 = a2_;')))
 L.append((h,b.replace('if (a1 | a2) {','if ((u16)(a1_ | a2_)) { u16 a1 = a1_;').replace('md = a2 >> 13;','md = (u16)a2_ >> 13;').replace('a2 >>','(u16)a2_ >>')))
G('00a880cc','Ev* e, u32 a1_, u32 a2_','P2Evjj',L,'int',w=1500)
G('00a880cc','Ev* e, int a1_, int a2_','P2Evii',L,'int',w=300)
G('00a880cc','Ev* e, u16 a1, u16 a2','P2Evtt',D,'int',w=300)
