import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/tym/p8_00abec00.cpp').read()
i=s.index('void* r = '); j=s.index('return r; }'); 
A='g_0141c5d8_.m_8->v0(n, p->m_392 | 0x10640100, 0, 0)'; F='g_0141c5d8_.m_8->v4(%s, p->m_392 | 0x10640100, 0, 0); '; L='fn_00adea8c("fios dearchiver: allocator did not return a buffer"); '
V=[]
for bod in ('void* r = 0; void* q = '+A+'; if (q) { r = q; if ((u32)q & ((1 << p->m_392) - 1)) { '+L+F%'q'+'r = 0; } } ',
 'void* r = 0; void* q = '+A+'; if (q) { r = q; if ((u32)q & ((1 << p->m_392) - 1)) { '+L+F%'r'+'r = 0; } } ',
 'void* r = 0; if (void* q = '+A+') { if ((u32)q & ((1 << p->m_392) - 1)) { '+L+F%'q'+' } else r = q; } ',
 'void* q = '+A+'; if (!q) return 0; if ((u32)q & ((1 << p->m_392) - 1)) { '+L+F%'q'+'q = 0; } void* r = q; ',
 'void* q = '+A+'; void* r = 0; if (q) { r = q; if ((u32)r & ((1 << p->m_392) - 1)) { '+L+F%'r'+'r = 0; } } ',
 'void* r = '+A+'; if (r) { if ((u32)r & ((1 << p->m_392) - 1)) { '+L+F%'r'+'r = 0; } } else r = 0; ',
 'void* r = '+A+'; if (!r) return 0; if ((u32)r & ((1 << p->m_392) - 1)) { '+L+F%'r'+'return 0; } '):
  V.append(s[:i]+bod+s[j:])
go('00abec00',V)
s=open(S+'/tym/p6_00aca484.cpp').read(); V=[]
s=s.replace('void *m_0, *m_4, *m_8; char* p; u64 m_16; void* m_24; S80() : m_8(0), m_16(0), m_24(0) { }','void *m_0, *m_4; T8 m_8; char* p; u64 m_16; T24 m_24; void cl() { CC } S80() CT').replace('char* m_152','T152 m_152')
for t24 in ('u32','void*'):
 for t152 in ('u32',):
  for ct in (': m_8(0), m_24(0) { }','{ m_8 = 0; m_24 = 0; }',': m_0(0), m_4(0), m_8(0), m_24(0) { }'):
   for cc in ('m_0 = 0; m_4 = 0; m_16 = 0;','m_4 = 0; m_0 = 0; m_16 = 0;','m_16 = 0; m_0 = m_4 = 0;','m_0 = m_4 = 0; m_16 = 0;'):
    for bd in ('m_52.m_0 = a; m_80.cl(); m_152 = 0;','m_80.cl(); m_52.m_0 = a; m_152 = 0;','m_152 = 0; m_80.cl(); m_52.m_0 = a;','m_152 = 0; m_52.m_0 = a; m_80.cl();'):
     V.append(s.replace('CT',ct).replace('CC',cc).replace('T8 ','void* ').replace('T24',t24).replace('T152',t152).replace('m_52.m_0 = a; m_152 = 0;',bd))
go('00aca484',V)
