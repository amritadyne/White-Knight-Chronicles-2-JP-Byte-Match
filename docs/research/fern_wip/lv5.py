from lv import *
T={}
for a in (0xf257d8,0xf25cd8,0xf25eb4,0xef5b98,0xf25508):
    ev=events(a)
    for od in range(4):
        for l in range(2):
          for fl in (H.FLAG0,''):
              try: T['%08x'%a,od,l,fl[:3]]=H.source(o,ev,l,dict(order=od,flag=fl))
              except Exception as x: print('%08x'%a,repr(x))
for x in score(T): print(x)
for k,v in T.items():
    if k[1:3]==(1,0): open('build/try/refl/%s.cpp'%k[0],'w').write(v+'// as %s %s\n'%(H.SYMBOL,k[0]))
