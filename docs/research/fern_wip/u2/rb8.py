import random
s=open(__import__('os').environ['S']+'/u2/rb7.py').read(); exec(s[:s.index("V=[]\nM0=")])
random.seed(1)
V=[]
A0=['u32 r0 = (r & ~127) + 30976;']
R=['u32 r = c->m_4 * al(c->m_0, 128) + al(c->m_4 * 12, 128) + 1023 + (c->m_52 * (c->m_48 * 256) + c->m_0 * c->m_48); u32 v0 = (r & ~127) + 30976;',
'u32 q = c->m_52 * (c->m_48 * 256) + c->m_0 * c->m_48; u32 r = c->m_4 * al(c->m_0, 128) + al(c->m_4 * 12, 128) + 896; u32 v0 = al(q + r, 128) + 30976;',
'u32 v0 = al(c->m_4 * al(c->m_0, 128) + al(c->m_4 * 12, 128) + 896 + c->m_48 * 256 * c->m_52 + c->m_0 * c->m_48, 128) + 30976;',
'u32 v0 = al(c->m_48 * 256 * c->m_52 + c->m_0 * c->m_48 + (c->m_4 * al(c->m_0, 128) + al(c->m_4 * 12, 128) + 896), 128) + 30976;',
'u32 v0 = al(c->m_0, 128) * c->m_4; v0 += al(c->m_4 * 12, 128); v0 += 896; v0 += c->m_48 * 256 * c->m_52 + c->m_0 * c->m_48; v0 = al(v0, 128) + 30976;',
'u32 v0 = al(c->m_0, 128) * c->m_4 + al(c->m_4 * 12, 128); v0 = v0 + 896 + (c->m_48 * 256 * c->m_52 + c->m_48 * c->m_0); v0 = al(v0, 128) + 30976;']
B=['u32 v8 = al(c->m_40 * c->m_32 + c->m_16 * c->m_24, 1 << 20);','u32 v8 = al(c->m_16 * c->m_24 + c->m_32 * c->m_40, 1 << 20);','u32 v8 = al(c->m_16 * c->m_24 + c->m_40 * c->m_32, 1 << 20);']
C=['u32 v16 = al(al(c->m_40 * c->m_36, 128) + c->m_28, 128);','u32 v16 = (al(c->m_40 * c->m_36, 128) + al(c->m_28, 128)) & ~127;','u32 v16 = al(c->m_36 * c->m_40, 128) + al(c->m_28, 128);']
ST=['o->m_0 = v0;','o->m_4 = 128;','o->m_8 = v8;','o->m_12 = 1 << 20;','o->m_16 = v16;','o->m_20 = 128;']
SO=[ST,[ST[5],ST[1],ST[2],ST[4],ST[3],ST[0]],[ST[0],ST[2],ST[4],ST[1],ST[3],ST[5]],[ST[5],ST[4],ST[3],ST[2],ST[1],ST[0]],[ST[1],ST[3],ST[5],ST[0],ST[2],ST[4]]]
for a in R:
 for b in B:
  for c in C:
   for loc in itertools.permutations((a,b,c)):
    for so in SO: V.append(h+'void f(const Cf* c, Oz* o) { '+' '.join(loc)+' '+' '.join(so)+' }\n// as ._Z1fPK2CfP2Oz 00b323c8\n')
print(len(V)); go('00b323c8',V)
