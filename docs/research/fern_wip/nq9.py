import sys,re,os; sys.argv=sys.argv
from nq4 import *
hd3=hd2.replace('u32 w72, w76, w80, mx, cv;','u32 w72, w76, w80; u32 mx, cv;')
F.clear(); OO=[]
seq=[]
for q in (['mx','cv','st','n','a','eq','b','port','f','c'],['st','mx','cv','n','a','eq','b','port','f','c'],['mx','cv','st','n','a','b','eq','port','f','c'],['mx','cv','st','n','a','b','c','eq','port','f'],['mx','cv','st','a','b','c','n','eq','port','f'],['st','n','a','b','c','mx','cv','eq','port','f'],['n','st','a','mx','cv','b','eq','port','f','c'],['mx','cv','eq','st','n','a','b','c','port','f'],['mx','cv','eq','port','st','n','a','b','c','f'],['mx','cv','eq','port','st','n','a','b','f','c'],['mx','cv','eq','st','n','a','b','port','f','c']):
  for a_ in range(6):
    t=q[:]; t.insert(a_,'s'); seq.append(t)
for vol in (0,1):
 for q in seq:
  o=' '.join(q); h=hd3 if vol else hd3.replace('volatile u32 w72','u32 w72').replace('volatile u64 st','u64 st')
  OO.append(o+' v%d'%vol); C('00b76218','P1RjP2Sp',h+' '.join(base[x] for x in q)+' return 0; }')
if __name__=='__main__':
  k=int(sys.argv[1]); L=F['00b76218'][k::3]; O3_=OO[k::3]
  from concurrent.futures import ThreadPoolExecutor
  sweep.flags(['-O3','-maltivec'])
  with ThreadPoolExecutor(2) as p: r=sorted(p.map(sweep.one,[('00b76218',2000+1000*k+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda x:x[0])
  for x in r[:4]: print(x[0],O3_[int(re.search(r'_(\d+)\.cpp',x[2])[1])-2000-1000*k],x[2])
  if r[0][0]==0: sweep.keep(r[0][2],'00b76218'); print('KEPT')
