import s5; from s5 import *
b=dict(sv['00b1c7b4'])['0']; F.clear()
i=b.index('stub_G* f('); body_=b[i:b.index('\n// as')]
inner=body_.replace('stub_G* f(','static inline stub_G* in(').replace('u32 t0 = fn_00b2e154(); ','').replace('o->f36 = fn_00b2e154() - t0; ','')
for k,v in {'a':'u32 t0 = fn_00b2e154(); stub_G* o = in(t, r); o->f36 = fn_00b2e154() - t0; return o;','b':'u32 t0 = fn_00b2e154(); stub_G* o = in(t, r); u32 t1 = fn_00b2e154(); o->f36 = t1 - t0; return o;'}.items():
  F.setdefault('00b1c7b4',[]).append((k,b.replace(body_,inner+'\nstub_G* f(void* t, Rd* r) { %s }'%v)))
if __name__=='__main__': main()
