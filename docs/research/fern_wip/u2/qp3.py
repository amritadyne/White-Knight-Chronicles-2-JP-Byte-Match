exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
s=open(S+'/keep/hj_00b3270c.cpp').read(); V=[]
for al in ('(v + a - 1) & ~(a - 1)','(v + (a - 1)) & ~(a - 1)','(a - 1 + v) & ~(a - 1)','(v + a - 1) & -a','(v + 127) & ~127'):
 for mu in ('n * 12','12 * n','n * (u32)sizeof(Es)','(u32)((Es*)0 + n)','n * 16 - n * 4','(n << 4) - (n << 2)','(u32)(&s[n]) - (u32)s'):
  for nt in ('u32 n','int n'):
   for mt in ('u32 mem','char* mem','void* mem'):
    z=s.replace('(v + a - 1) & ~(a - 1)',al).replace('al(n * 12, 128)','al(%s, 128)'%mu)
    if nt=='int n': z=re.sub(r'(void f\([^)]*)u32 n',r'\1int n',z).replace('Bqjjjj','Bqjjij').replace('u32 i = 0; i','int i = 0; i')
    if mt!='u32 mem': z=re.sub(r'(void f\(Bq\* b, )u32 mem',r'\1'+mt,z).replace('P2Bqjj','P2Bq%sj'%('Pc' if 'char' in mt else 'Pv'))
    V.append(z)
go('00b3270c',V,'u2_00b3270c.cpp')
