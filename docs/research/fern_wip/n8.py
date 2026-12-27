from nb import *
b=src('00b1d394')[1]
E=[]
base=[('stub_G$* f$(void* t, Rd$* r) { stub_G$* o = new stub_G$;','stub_G$* f$(void* t, Rd$* r) { u32 t0 = fn_00b2e154(); stub_G$* o = new stub_G$;'),('case 44:','case 21:'),('case 24:','case 22:'),('fn_00b23834(o); return o;','fn_00b239f8(o); o->f36 = fn_00b2e154() - t0; return o;'),('stub_fn_00b1d034(void','stub_fn_00b1c454(void'),('stub_fn_00b1d034(t','stub_fn_00b1c454(t'),('void fn_00b23834(void*);','void fn_00b239f8(void*); u32 fn_00b2e154();'),('char y[36];','char y[12]; u32 f36; char y2[16];')]
N('00b1c7b4','00b1d394',[base,[x for x in base[:3]]+[('fn_00b23834(o); return o;','fn_00b239f8(o); const u32 t1 = fn_00b2e154(); o->f36 = t1 - t0; return o;')]+base[4:]],show=1800)
