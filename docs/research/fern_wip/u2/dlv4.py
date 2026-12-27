from dlv import *
z=open(S+'/dl_ffi/dl.c').read(); o=fun(z,'fn_00b9d384'); V=[]; N=[]
b='int fn_00b9d384(void* msp) { mstate m = (mstate)msp; size_t used; if (PREACTION(m)) return 1; if (!is_initialized(m)) { fn_00b9d070(m, 0, (void*)-1, 3, 0); return 1; } INUSE(m, used) fn_00b9d070(m, 0, (void*)-1, 3, 0); %s }'
for gt in ('mstate gm','void* gm','size_t gm','int gm','mstate volatile gm','const struct malloc_state* gm'):
  for f in ('if (m == mparams.gm) return used < 16; return used < 512;','if ((void*)m == mparams.gm) return used < 16; return used < 512;','if ((size_t)m == mparams.gm) return used < 16; return used < 512;','if (m != mparams.gm) return used < 512; return used < 16;','if ((int)m == mparams.gm) return used < 16; return used < 512;','{ mstate g = (mstate)mparams.gm; if (m == g) return used < 16; } return used < 512;','{ struct malloc_params* q = &mparams; if (m == q->gm) return used < 16; } return used < 512;'):
    V.append(z.replace(o,b%f).replace('mstate gm;',gt+';')); N.append((gt,f[:44]))
r=go('00b9d384',V,300); print([N[i] for _,i in r[:6]])
