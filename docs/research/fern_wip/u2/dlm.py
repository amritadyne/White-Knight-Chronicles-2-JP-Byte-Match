from dlv import *
z=open(S+'/dl_ffi/dl.c').read(); V=[];N=[]
z=z.replace('if ((mparams.limit != 0 && m->max_footprint + asize > mparams.limit) || sys_348(asize, g_page_ == 0x100000 ? 1024 : 512, &addr) != 0) tbase = CMFAIL; else tbase = (char*)addr;','if ((mparams.limit != 0 && m->max_footprint + asize > mparams.limit) || sys_348(asize, g_page_ == 0x100000 ? 1024 : 512, &addr) != 0) addr = -1; tbase = (char*)addr;')
assert 'addr = -1; tbase' in z
z=z.replace('      m->magic = mparams.magic;\n      init_bins(m);\n      if (is_global(m))','      m->magic = mparams.magic;@F@\n      init_bins(m);\n      if (@G@)')
for g in ('m == mparams.gm','(int)m == (int)mparams.gm','mparams.gm == m'):
  for f in ('m->mflags = mparams.default_mflags;',''):
    V.append(z.replace('@F@',f).replace('@G@',g)); N.append((g,f[:8]))
V.append(V[0].replace('m->magic = mparams.magic;m->mflags = mparams.default_mflags;','m->mflags = mparams.default_mflags; m->magic = mparams.magic;')); N.append('order')
r=go('00b9e8e8',V,0); print([(s,N[i]) for s,i in r]); open(S+'/dl_ffi/dl_m.c','w').write(V[r[0][1]])
