exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/gm/u2_00b33d60.cpp').read(); V=[]
l0=re.search(r'b->m_16 = 0; .*?TR',s)[0]
for hd in itertools.permutations(('b->m_0 = n;','b->m_12 = sz;','b->m_4 = (u32)mem;','b->m_8 = (Es*)mem;')):
 for st in ('d = sz + d;','d += sz;'):
  for lp in ('u32 i = 0; i != n','u32 i = 0; i < n','int i = 0; i != n'):
   for dd in ('u32 d = (u32)((char*)mem + al(n * 12, 128));','char* d = (char*)mem + al(n * 12, 128);'):
    if 'char' in dd and 'sz + d' in st: continue
    V.append(s.replace(l0,' '.join(hd)+' Es* s = (Es*)mem; %s for (%s; i++) { s[i].m_0 = (u32)d; s[i].m_4 = 0; s[i].m_8 = 0; %s } TR'%(dd,lp,st)).replace('00b33d60','00b3270c'))
go('00b3270c',V,'u2_00b3270c.cpp')
