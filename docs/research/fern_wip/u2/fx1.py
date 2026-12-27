from pad import *
z=open(S+'/dl_ffi/dl_m4.c').read()
i,j=cut(z,'00b9cfbc'); o=z[i:j]
O='mparams.magic = (size_t)0x58585858U; mparams.mmap_threshold = s; mparams.trim_threshold = s - 1; mparams.page_size = s; mparams.granularity = s;'
n=re.sub(r'mparams\.magic = .*?mparams\.page_size = s;',O,o); 
n2=re.sub(r'mparams\.magic = .*?mparams\.page_size = s;','mparams.magic = (size_t)0x58585858U; mparams.mmap_threshold = s; mparams.trim_threshold = s - 1; mparams.page_size = mparams.granularity = s;',o)
r=gos('00b9cfbc',[z[:i]+x+z[j:] for x in (o,n,n2)],300)
i,j=cut(z,'00b9d384'); o=z[i:j]; V=[];N=[]
for t in ('mstate gm','mspace gm','void* gm'):
  for c in ('m == mparams.gm','msp == mparams.gm','is_global(m)','mparams.gm == m','(int)m == (int)mparams.gm','mparams.gm == msp'):
    for f in (o,):
      x=(z[:i]+o.replace('m == mparams.gm',c)+z[j:]).replace('mstate gm;',t.replace('mspace','void*')+';'); V.append(x); N.append((t,c))
r=gos('00b9d384',V,300); print([(s,s2)+N[k] for s,s2,k in r][:8])
