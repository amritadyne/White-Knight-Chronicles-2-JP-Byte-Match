import w4; from w4 import *
F.clear()
base=bld('ZF','TC','w',1,'u16 k, x, b;',FX['0'],0)
VI='(__attribute__((altivec(vector__))) int)'
TC2={'d':TC['d'],'c':TC['c'],'a':TC['a']}
ST='void set(const Vx& x, const Vx& y) { a = x; b = y; }'; assert ST in base
S2={'0':ST,'1':'void set(const Vx& x, const Vx& y) { __builtin_altivec_stvx(%sx.q, 0, (void*)this); __builtin_altivec_stvx(%sy.q, 16, (void*)this); }'%(VI,VI),
'2':'void set(const Vx& x, const Vx& y) { a.st(x.q); b.st(y.q); }'}
VS='void st(const Qd& k) { __builtin_altivec_stvx(%sk, 0, (void*)this); } '%VI
Z2={'0':'a.z2(); b.z2();','1':'a.z2(); b.z2();'}
for sk,sv in S2.items():
 for tk in ('a','P'):
  for fk,fx in (('0',FX['0']),('1','__builtin_altivec_stvx(0,0,0);')):
   if fk=='1': continue
   for dv in (0,1,2):
    tc=TC['a'] if tk=='a' else 'Vx p(v[0], v[1], v[2]); Vx q(v[3], v[4], v[5]); o->bd.set(p, q);'
    t=base.replace('ZF','a.z2(); b.z2();').replace('TC',tc).replace(ST,sv).replace('Vx& operator=',VS+'Vx& operator=')
    if dv==1: t=t.replace('float v[6]; while','float v[6]; Bd& w = o->bd; while').replace('o->bd.set','w.set')
    if dv==2: t=t.replace('struct Bd { Vx a, b;','struct __attribute__((aligned(16))) Bd { Vx a, b;')
    A_('00b1b0e4','%s%s%d'%(sk,tk,dv),t)
if __name__=='__main__': main()
