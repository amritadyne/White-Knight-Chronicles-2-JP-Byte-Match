from alt import *
s=open(S+'/keep/hz_00ab7fc0.cpp').read()
o=re.search(r'u64 m_32a : 1; u64 m_32b : 1; u64 m_32 : 30; u64 m_32d : 32;',s)[0]
V=[s.replace(o,x) for x in ('u64 m_32a : 1; u64 m_32b : 1; u32 m_32 : 30; u64 m_32d : 32;','u32 m_32a : 1; u32 m_32b : 1; u32 m_32 : 30; u32 m_32d;','u32 m_32a : 1; u32 m_32b : 1; u32 m_32 : 30; u64 m_32d : 32;')]
V+=[s.replace(o,'union { struct { u64 m_32a : 1; u64 m_32b : 1; u64 m_32 : 30; u64 m_32d : 32; }; struct { u32 xa : 1; u32 xb : 1; u32 x : 30; }; };').replace('p->m_228[i].m_32,','p->m_228[i].x,')]
run('00ab7fc0',V,300)
