import no1; from no1 import *
z0=open(os.environ['S']+'/keep/00b7578c_24.cpp').read(); X='extern "C" int fn_00b75f94(u64, u64, u64, u64, u16, u16);'
b=st(0,'fn_00b75f94',['u64','u64','u32','u32','u16','u16'])
F.clear()
for r in (b,b.replace('static ',''),b.replace('static ','').replace('noinline','noinline, weak'),b.replace('static ','')+'#define V1\n',b.replace('noinline','noinline, used')):
  for v in ('void','int'):
    t=z0.replace(X,r)
    if v=='int': t=t.replace('void f(','int f(').replace('if (t) fn_','if (t) return fn_')
    C('00b7578c','P1QjP1E',t)
if __name__=='__main__':
  for i,(l,s) in enumerate(F['00b7578c']): print(i,sweep.one(('00b7578c',800+i,l,s))[0])
