from alt import *
s=open(S+'/keep/hz_00ab7fc0.cpp').read(); m=re.search(r'p->m_228\[i\]\.m_24, p->m_228\[i\]\.m_32,',s); print(bool(m))
V=[s.replace(m[0],'p->m_228[i].m_24, %sp->m_228[i].m_32,'%c) for c in ('(u32)','(int)','(u32)(int)')]
V+=[s.replace('void fn_00ad94c0(const char*, u64, u64, int','void fn_00ad94c0(const char*, u64, %s, int'%c) for c in ('u32','int','s64')]
V+=[v.replace('u64 m_32a : 1; u64 m_32b : 1; u64 m_32 : 30; u64 m_32d : 32;',x) for x in ('u64 m_32a : 1; u64 m_32b : 1; u64 m_32 : 30; u64 m_32d : 32; ',) for v in (s.replace('p->m_228[i].m_32,','p->m_228[i].m_32 & 0x3fffffff,'),)]
run('00ab7fc0',V,300)
