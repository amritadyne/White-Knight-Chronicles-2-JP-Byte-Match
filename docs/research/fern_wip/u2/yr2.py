from alt import *
s=src('00acc3c0'); print(s[-900:])
V=[]
c='fn_00acc2d0(p, f, b, c, d);'
V.append(s.replace('extern "C" int fn_00acc2d0(void*, Fd*, void*, void*, void*);','extern "C" void fn_00acc2d0(void*, Fd*, void*, void*, void*);'))
for k in ('u64','s64','int','u32'): V.append(s.replace('fn_00acc2d0(void*, Fd*,','fn_00acc2d0(void*, %s,'%k).replace(c,c.replace(' f,',' (%s)f,'%(k if k in('int','u32') else k+')(u32'))))
# method: this = p
V.append(s.replace('extern "C" int fn_00acc2d0(void*, Fd*, void*, void*, void*);','extern "C" int fn_00acc2d0(void*, Fd&, void*, void*, void*);').replace(c,c.replace(' f,',' *f,')))
V.append(s.replace('extern "C" int fn_00acc2d0(void*, Fd*, void*, void*, void*);','extern "C" int fn_00acc2d0(void*, Fd&, void*, void*, void*);').replace(c,c.replace(' f,',' f,')).replace('Fd* f,','Fd& f,').replace('f->','f.').replace('PvP2Fd','PvR2Fd'))
r,D=bat.score('00acc3c0',V,fl=['-O2']); print(r); k=r.index(min(r)); bat.show('00acc3c0',D[k],900)
