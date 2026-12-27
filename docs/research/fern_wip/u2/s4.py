import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/s2.py').read(); T2s=t; exec(t[:t.index("for v in VEC:")]); t=T2s
O=[]
for h,A,B in (('char m_48[16976];','*(s64*)&s->m_48[I * 128 + 656]','*(s64*)&s->m_48[J * 128 + 512]'),
 ('struct { s64 a, b; } m_48[1061];','s->m_48[I * 8 + 41].a','s->m_48[J * 8 + 32].a'),
 ('struct { s64 w[16]; } m_48[132];','s->m_48[I + 5].w[2]','s->m_48[J + 4].w[0]'),
 ('s64 m_48[2122];','*(s->m_48 + (I * 16 + 82))','*(s->m_48 + (J * 16 + 64))'),
 ('s64 m_48[2122];','*(s64*)((char*)&s->m_48[0] + (I * 128 + 656))','*(s64*)((char*)&s->m_48[0] + (J * 128 + 512))'),
 ('s64 m_48[2122];','((Sv*)&s->z0[I * 128 + 656])->m_48','((Sv*)&s->z0[J * 128 + 512])->m_48'),
 ('s64 m_48[2122];','((Sv*)(s->z0 + I * 128 + 656))->m_48','((Sv*)(s->z0 + J * 128 + 512))->m_48')):
  for q in ('if (s->m_17024 > 0 && (int)B >= 0) { s->m_19096 += 3; s->m_17024++; } else { s->m_19096 += 2; s->m_17024++; }','int i = s->m_17024; if (i > 0 && (int)B >= 0) { s->m_19096 += 3; s->m_17024 = i + 1; } else { s->m_19096 += 2; s->m_17024 = i + 1; }'):
    O.append('typedef long long s64; struct Sv { char z[48]; s64 m_48; }; struct Tt { char z0[48]; '+h+' int m_17024; char z17028[2068]; int m_19096; char z19100[1124]; u32 m_20224; union { int m_20228; struct { unsigned short q, m_20230; } h; }; };\nvoid f(Tt* s) { '+(A+' = s->h.m_20230 | 0x30000; s->m_20224 += (s->m_20228 + 3) & ~3; '+q.replace('B',B)).replace('I','s->m_17024').replace('J','s->m_17024')+' }\n// as ._Z1fP2Tt 00a90180\n')
go('00a90180',O)
t=open(S+'/u2/r4.py').read(); exec(t[:t.index("r=bat.score")]) 
t=open(S+'/u2/s2.py').read(); exec(t[t.index("print('--80b10')"):t.index("go('00a80b10',P)")])
x,D=bat.score('00a80b10',P[:6]); print(x); bat.show('00a80b10',D[3],900)
