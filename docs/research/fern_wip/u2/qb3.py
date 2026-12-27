from alt import *
import bat
s=src('00b33d60'); V=[]
m=re.search(r'(u32 k = .*?; )?u32 d = [^;]*;',s)[0]; print(m)
for mt,mg in (('u32','j'),('char*','Pc'),('int','i'),('Es*','P2Es')):
 for dt in ('u32','char*','int'):
  for ex in ('u32 k = al(n * 12, 128); D d = (D)((u32)mem + k);','D d = (D)((char*)mem + al(n * 12, 128));','D d = (D)((char*)mem + (int)al(n * 12, 128));','u32 k = al(n * 12, 128); k += (u32)mem; D d = (D)k;','D d = (D)mem; d += al(n * 12, 128);','D d = (D)al((u32)mem + n * 12, 128);','char* e_ = (char*)mem; D d = (D)(e_ + al(n * 12, 128));','D d = (D)&((char*)mem)[al(n * 12, 128)];'):
   z=s.replace(m,ex.replace('D',dt)).replace('u32 mem, u32 sz',mt+' mem, u32 sz',1) 
   z=re.sub(r'void f\(Bq\* b, \S+ mem','void f(Bq* b, %s mem'%mt,z).replace('P2Bqjjjj',{'P2Es':'P2BqP2Esjjj'}.get(mg,'P2Bq%sjjj'%mg))
   z=z.replace('b->m_4 = mem;','b->m_4 = (u32)mem;').replace('e->m_0 = d;','e->m_0 = (u32)d;').replace('.m_0 = d;','.m_0 = (u32)d;')
   z=re.sub(r'if \(!\((.*?)\)\) __asm','if (!(\\1)) __asm',z)
   z=z.replace('TR(d <= mem + tot)','TR((u32)d <= (u32)mem + tot)').replace('TR(mem + tot >= d)','TR((u32)mem + tot >= (u32)d)')
   V.append(z)
r,D=bat.score('00b33d60',V,fl=['-O2']); print(r); k=r.index(min(r)); bat.show('00b33d60',D[k],600)
if r[k]==0: open(S+'/gm/u2_00b33d60.cpp','w').write(V[k]); print(V[k][-900:])
