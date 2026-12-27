import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/tym/p8_00abec00.cpp').read()
b='r = 0; g_0141c5d8_.m_8->v4(r, p->m_392 | 0x10640100, 0, 0);'; assert b in s
go('00abec00',[s.replace(b,'g_0141c5d8_.m_8->v4(r, p->m_392 | 0x10640100, 0, 0); r = 0;')])
s=open(S+'/tym/p6_00aca484.cpp').read(); V=[]
s=s.replace('void *m_0, *m_4, *m_8; char* p; u64 m_16; void* m_24; S80() : m_8(0), m_16(0), m_24(0) { }','void *m_0, *m_4, *m_8; char* p; u64 m_16; void* m_24; S80() CT')
for ct in (': m_8(0), m_24(0) { }',': m_8(0), m_24(0) { m_0 = 0; m_4 = 0; m_16 = 0; }',': m_8(0), m_24(0) { cl(); } void cl() { m_0 = 0; m_4 = 0; m_16 = 0; }',': m_0(0), m_4(0), m_8(0), m_16(0), m_24(0) { }'):
 for bd in ('m_52.m_0 = a; m_80.m_0 = 0; m_80.m_4 = 0; m_80.m_16 = 0; m_152 = 0;','m_52.m_0 = a; m_152 = 0;','m_52.m_0 = a; m_80.m_4 = 0; m_80.m_0 = 0; m_80.m_16 = 0; m_152 = 0;','m_152 = 0; m_80.m_0 = 0; m_80.m_4 = 0; m_80.m_16 = 0; m_52.m_0 = a;'):
  for fm in ('u32 m_216; ua m_220, m_224;',):
   V.append(s.replace('CT',ct).replace('m_52.m_0 = a; m_152 = 0;',bd))
go('00aca484',V)
