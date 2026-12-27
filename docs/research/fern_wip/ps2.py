import ps1
from ps1 import *
conds=[]
for x,y in (('p < 0','h->sz < p'),('p < 0','p > h->sz')):
    nx,ny='p >= 0',y.replace('<','>=') if '<' in y else y.replace('>','<=')
    conds+=['unlikely(%s) || !unlikely(%s)'%(x,ny),'unlikely(%s) || likely(%s)'%(x,y),'unlikely(%s || %s)'%(x,y),'unlikely(unlikely(%s) || unlikely(%s))'%(x,y),'!likely(%s && %s)'%(nx,ny),'unlikely(%s) || %s'%(x,y),'%s || %s'%(x,y),'unlikely(%s) || unlikely(%s)'%(x,y),'!(likely(%s) && unlikely(%s))'%(nx,ny)]
o1['P']=['if (%s) r = 0x8001070b; if (%s) h->pos = p;'%(c,g) for c in conds for g in ('likely(r == 0)','r == 0','!unlikely(r)')]
o1['M']=['1']; o1['S']=o1['S'][:3]
if __name__=='__main__': desc(a,o1,g1,60)
