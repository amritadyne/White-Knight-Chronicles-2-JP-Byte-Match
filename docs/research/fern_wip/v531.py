import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from v529 import *
def f2(x,fl=HK): 
  B=comp(SY3,x,fl); return feat(B)+(' M' if any(l.startswith('addi') and l.endswith(',-6') for l in B) else '')+' '+','.join(l[3:6] for l in B if l.startswith('or r'))
UJ='u32 j_ = '+M+'; '
F_='for (int i = 0; i < k; i++) { '
R_={'s1':(J_+F_,'const Pr* r = (const Pr*)((const char*)p + (j_ << 4)); const u16* z = &r->kh + i * 8; '),
's2':(UJ+F_,'const Pr* r = (const Pr*)((const char*)p + (j_ << 4)); const u16* z = &r->kh + i * 8; '),
's3':(UJ+F_,'const Pr* r = (const Pr*)((const char*)p + (j_ << 4)); const u16* z = &r[i].kh; '),
's4':(UJ+F_,'const Pr* r = (const Pr*)((u32)p + (j_ << 4)); const u16* z = &r->kh + i * 8; '),
's5':(UJ+F_,'const Pr* r = (const Pr*)((j_ << 4) + (u32)p); const u16* z = &r->kh + i * 8; '),
'v1':(UJ+F_,'const Pr* r = (const Pr*)((const V*)p + j_); const u16* z = &r->kh + i * 8; '),
't1':(UJ+F_,'const Pr* r = &p[(int)j_]; const u16* z = &r->kh; z += i * 8; '),
't2':(UJ+F_,'const u16* z = &p[j_].kh; z += i << 3; '),
't3':(UJ+F_,'const Pr* r = p; r += j_; const u16* z = &r->kh + i * 8; ')}
for k_,v in R_.items(): ZZ[k_]=('int k = n.cnt;',v[0]+v[1])
if __name__=='__main__':
 for zz in R_:
  try: print(zz,f2(base('d','a',zz)))
  except Exception as e: print(zz,'err')
