from pos import *
V=[];N=[]
G='(mstate)(int)m == mparams.gm'
for ty,cp in (('int','(int)m == mparams.gm'),('int','m == (mstate)mparams.gm'),('size_t','(size_t)m == mparams.gm'),('size_t','m == (mstate)mparams.gm'),('struct malloc_state *const','m == mparams.gm'),('mstate volatile','m == mparams.gm'),('u64','(u32)m == mparams.gm')):
    b=base.replace('    mstate gm;','    %s gm;'%ty).replace(G,cp)
    if ty in('int','size_t','u64'): b=b.replace('mstate g = mparams.gm;','mstate g = (mstate)(u32)mparams.gm;').replace('mparams.gm = g = (mstate)m;','{ g = (mstate)m; mparams.gm = (u32)g; }')
    if 'const' in ty: b=b.replace('mparams.gm = g = (mstate)m;','{ g = (mstate)m; *(mstate*)&mparams.gm = g; }')
    V.append(b); N.append((ty,cp))
for i,p,s,b in sorted(ev(V,pads=(126,)),key=lambda x:x[2]): print(s,p,b,N[i])
