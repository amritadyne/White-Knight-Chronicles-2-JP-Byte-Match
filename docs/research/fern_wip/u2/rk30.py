T1=open(__import__('os').environ['S']+'/u2/rk29.py').read(); exec(T1[:T1.index("exec(T2)")])
T3=T2[T2.index("RR="):T2.index("go2('00b2f978'")].split('\n')[0]; RR='const volatile Rf& s'
f=lambda c,b:c+'inline void Bs::st(%s, u32 off, u32 n) { %s }\nBs::Bs(%s, u32 off, u32 n) { st(s, off, n); }\n// as ._ZN2BsC1ERVK2Rfjj 00b2f978\n'%(RR,b,RR)
for i in (1,4):
  r=tryd.score('00b2f978',[f(*VS[i])],['-O3'])[0]; print(NS[i],r[0],'; '.join(r[1])[:1500])
