exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/keep/hj_00b0be08.cpp').read(); V=[]
st=['p->m_16 = a;','p->m_20 = k;','p->m_24 = n;']
o=re.search(r'p->m_\d+ = \w; p->m_\d+ = \w; p->m_\d+ = \w;',s)[0]
for p in itertools.permutations(st):
 for pr in ('fn_00b2e4dc(u32, u32)','fn_00b2e4dc(u64, u32)','fn_00b2e4dc(int, u32)'):
  for q in ('const void*, u32','const void*, u64','const void*, int'):
   for m in ('u32 rs','int rs'):
    z=s.replace(o,' '.join(p)).replace('fn_00b2e4dc(u32, u32)',pr).replace('const void*, u32',q)
    if m=='int rs': z=z.replace('void rs(u32 m)','void rs(int m)').replace('m == n','(u32)m == n')
    V.append(z)
go('00b0be08',V,'u2_00b0be08.cpp')
