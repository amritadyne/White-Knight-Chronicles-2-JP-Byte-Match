import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n930 import *
def tr(*f,**k):
  try: return g(*f,**k)
  except AssertionError as e: print('miss',str(e)[:50]); return None
def pad(n,at='  const E e0 ='): 
  ln='#define P1_ x = x * 3 + (x >> 1);\nstatic inline __attribute__((always_inline)) void pad_(u32 x) { %s }\n'%('P1_ '*n)
  return lambda t:t.replace('struct Mw_'+A+' {',ln+'struct Mw_'+A+' {',1).replace(at,'  pad_(neg);\n'+at,1)
OP=lambda d:rp(('#define XS_MY2 2\n','#define XS_MY2 2\n#define '+d+'\n'))
AIL='#define XS_AI __attribute__((always_inline))\n'
V={'0':rp(),'my2':rp(('#define XS_MY2 2\n','#define XS_MY2\n')),'nomy2':rp(('#define XS_MY2 2\n','')),'noai':rp((AIL,'')),
'pad50':pad(50),'pad100':pad(100),'pad200':pad(200),'pad400':pad(400),
'thr':rp(('Oi_%s& asc(E c) __asm__'%A,'Oi_%s& asc(E c) throw() __asm__'%A)),
'as1':rp(('sg.assigni(p->ns(), 0, (u32)-1)','as1(sg, p->ns())')),
}
for d in ('XS_WMT','XS_AIG __attribute__((always_inline))','XS_AIE __attribute__((always_inline))','XS_DTIN','XS_LENT','XS_FILLT','XS_SYS','XS_CCI'): V['o'+d[3:]]=OP(d)
if __name__=='__main__':
  J=[(tr(V[k]),k) for k in V]; ev([j for j in J if j[0]])
