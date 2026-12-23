import s3; from s3 import *
b=dict(F['00b1d394'])['h']; F.clear()
def mk(x,cal,sz,k1,k2,dt):
  return b.replace('00b1d394',x).replace('fn_00b1d034',cal).replace('case 44:','case %d:'%k1).replace('case 24:','case %d:'%k2).replace('fn_00b23834',dt).replace('char y[36]','char y[%d]'%(sz-24))
F['00b1db5c']=[('0',mk('00b1db5c','fn_00b1d7fc',52,52,53,'fn_00b238c8'))]
F['00b1e324']=[('0',mk('00b1e324','fn_00b1dfc4',48,43,23,'fn_00b23960'))]
t=mk('00b1c7b4','fn_00b1c454',56,21,22,'fn_00b239f8')
F['00b1c7b4']=[(str(i),t.replace('void fn_00b239f8(void*);','void fn_00b239f8(void*); u32 fn_00b2e154();').replace('char y[32]','char y[12]; u32 f36; char w[16]').replace('stub_G* o = new','%s = fn_00b2e154(); stub_G* o = new'%c).replace('return o; }','%s return o; }'%d)) for i,(c,d) in enumerate((('u32 t0','o->f36 = fn_00b2e154() - t0;'),('int t0','o->f36 = fn_00b2e154() - t0;')))]
if __name__=='__main__': main()
