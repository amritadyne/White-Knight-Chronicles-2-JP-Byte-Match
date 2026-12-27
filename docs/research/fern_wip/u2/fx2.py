from pad import *
z=open(S+'/dl_ffi/dl_m4.c').read()
i,j=cut(z,'00b9cfbc'); z=z[:i]+re.sub(r'mparams\.magic = .*?mparams\.page_size = s;','mparams.magic = (size_t)0x58585858U; mparams.mmap_threshold = s; mparams.trim_threshold = s - 1; mparams.page_size = s; mparams.granularity = s;',z[i:j])+z[j:]
open(S+'/dl_ffi/dl_m5.c','w').write(z)
i,j=cut(z,'00b9d384'); o=z[i:j]; V=[];N=[]
tail='if (m == mparams.gm) return used < 16; return used < 512;'; assert tail in o
for t in ('mstate gm','mstate volatile gm','size_t gm','int gm','struct malloc_state* const* gm'):
  for c in ('m == mparams.gm','(size_t)m == mparams.gm','(int)m == mparams.gm','(int)msp == mparams.gm','(size_t)msp == mparams.gm'):
    for tl in (tail,'if (m != mparams.gm) return used < 512; return used < 16;','{ size_t lim = 512; if (m == mparams.gm) lim = 16; return used < lim; }','if (is_eq(m)) return used < 16; return used < 512;'):
      pre='static int is_eq(mstate m) { return m == mparams.gm; }\n' if 'is_eq' in tl else ''
      x=(z[:i]+(pre+o.replace(tail,tl)).replace('m == mparams.gm',c)+z[j:]).replace('mstate gm;',t+';'); V.append(x); N.append((t,c,tl[:20]))
r=gos('00b9d384',V,0); print([(s,s2)+N[k] for s,s2,k in r][:12])
i,j=cut(z,'00ba0988')
