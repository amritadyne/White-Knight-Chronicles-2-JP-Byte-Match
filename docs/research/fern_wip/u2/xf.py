exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
JQ0='typedef long long s64; %s struct Jq { char h[48]; %s int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x[1120]; int m_20224, m_20228; } %s;\n'
B='q->A = (u16)q->m_20228 | 0x30000; q->m_20224 += (q->m_20228 + 3) & ~3; if (q->m_17024 > 0 && (int)q->B >= 0) q->m_19096 += 3; else q->m_19096 += 2; q->m_17024++;'
for al in ('','__attribute__((aligned(128)))','__attribute__((aligned(16)))'):
 for pre,f,a,b in (('','u64 fl[2122];','fl[q->m_17024 * 16 + 82]','fl[(q->m_17024 - 1) * 16 + 80]'),
  ('','union { u64 fl[2122]; char c[1]; };','fl[q->m_17024 * 16 + 82]','fl[(q->m_17024 - 1) * 16 + 80]'),
  ('union Du { u64 u; struct { u32 a, b; } s; };','Du fl[2122];','fl[q->m_17024 * 16 + 82].u','fl[(q->m_17024 - 1) * 16 + 80].u'),
  ('union Du { u64 u; struct { u32 a, b; } s; };','Du fl[132][16]; Du g[10];','fl[q->m_17024 + 5][2].u','fl[q->m_17024 + 4][0].u'),
  ('union Du { u64 u[16]; u32 a[32]; };','Du fl[132]; u64 g[10];','fl[q->m_17024 + 5].u[2]','fl[q->m_17024 + 4].u[0]')):
  H=JQ0%(pre,f,al); E('00a90180','Jq* q','P2Jq',[B.replace('A',a,1).replace('q->B','q->'+b)])
