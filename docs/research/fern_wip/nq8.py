import sys,re,os; sys.argv=sys.argv
from nq4 import *
hd3=hd2.replace('u32 w72, w76, w80, mx, cv;','u32 w72, w76, w80; u32 mx, cv;')
F.clear(); OO=[]
for core in (['mx','cv','eq','port'],['cv','mx','eq','port'],['mx','cv','port','eq']):
 for a_ in range(5):
  for b_ in range(6):
   for c_ in range(3,7):
    q=core[:]; q.insert(a_,'s'); q.insert(b_,'n'); q.insert(c_,'f'); o=' '.join(q+['st','a','b','c'])
    if o not in OO: OO.append(o); C('00b76218','P1RjP2Sp',hd3+' '.join(base[x] for x in o.split())+' return 0; }')
if __name__=='__main__':
  k=int(sys.argv[1]); L=F['00b76218'][k::3]; O3_=OO[k::3]
  from concurrent.futures import ThreadPoolExecutor
  sweep.flags(['-O3','-maltivec'])
  with ThreadPoolExecutor(2) as p: r=sorted(p.map(sweep.one,[('00b76218',2000+1000*k+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda x:x[0])
  for x in r[:4]: print(x[0],O3_[int(re.search(r'_(\d+)\.cpp',x[2])[1])-2000-1000*k],x[2])
  if r[0][0]==0: sweep.keep(r[0][2],'00b76218'); print('KEPT')
