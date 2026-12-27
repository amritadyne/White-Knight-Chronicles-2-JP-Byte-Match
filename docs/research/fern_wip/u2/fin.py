from pad import *
z=open(S+'/dl_ffi/dl_m8.c').read()
z=z.replace('''      if (is_mmapped(oldp))
        newp = mmap_resize(m, oldp, nb);
      else if (oldsize >= nb) {''','      if (oldsize >= nb) {')
assert 'mmap_resize' not in z
def pd(s,n):
    L=['extern int d%d;'%(s+q) for q in range(n)]; return '\n'.join(' '.join(L[k:k+8]) for k in range(0,n,8))+'\n'
i=z.index('static int chk_small('); k,_=cut(z,'00b9dac4')
z=z[:i]+pd(0,29)+z[i:k]+pd(29,101)+z[k:]
open(S+'/dl_ffi/dl_m9.c','w').write(z)
