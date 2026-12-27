from pad import *
z=open(S+'/dl_ffi/dl_m5.c').read(); i,j=cut(z,'00b9d384'); o=z[i:j]
V=[z[:i]+o.replace('m == mparams.gm',c)+z[j:] for c in ('(mstate)(int)m == mparams.gm','(mstate)(size_t)m == mparams.gm','(mstate)(int)msp == mparams.gm','(int)m == mparams.gm')]
gos('00b9d384',V,300)
z=V[0]; z=z.replace('#define internal_malloc','#undef internal_malloc\n#define internal_malloc',1).replace('#define internal_free','#undef internal_free\n#define internal_free',1)
i=z.index('mmap_resize('); i,_=i,0
k=z.rindex('\nvoid* fn_00ba0738',0,z.index('newp = mmap_resize(')) ; z=z[:k]+'\nstatic mchunkptr mmap_resize(mstate m, mchunkptr oldp, size_t nb);'+z[k:]
open(S+'/dl_ffi/dl_m8.c','w').write(z)
