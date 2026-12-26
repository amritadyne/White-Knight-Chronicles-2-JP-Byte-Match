import nq4,sys; from nq4 import *
F.clear(); OO=[]
for core in (['mx','cv','eq','port'],['cv','mx','eq','port'],['mx','eq','cv','port'],['port','mx','cv','eq'],['eq','mx','cv','port']):
 for a_ in range(5):
  for b_ in range(6):
   for c_ in ((6,) if core[1:]!=['cv','eq','port'] else range(7)):
    q=core[:]; q.insert(a_,'s'); q.insert(b_,'n'); q.insert(c_,'f'); o=' '.join(q+['st','a','b','c'])
    if o not in OO: OO.append(o); C('00b76218','P1RjP2Sp',hd2+' '.join(base[x] for x in o.split())+' return 0; }')
if __name__=='__main__':
  k=int(sys.argv[1]); L=F['00b76218'][k::3]; O3_=OO[k::3]
  from concurrent.futures import ThreadPoolExecutor
  sweep.flags(['-O3','-maltivec'])
  with ThreadPoolExecutor(2) as p: r=sorted(p.map(sweep.one,[('00b76218',2000+1000*k+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda x:x[0])
  print(len(OO)); 
  for x in r[:4]: print(x[0],O3_[int(re.search(r'_(\d+)\.cpp',x[2])[1])-2000-1000*k])
  if r[0][0]==0: sweep.keep(r[0][2],'00b76218'); print('KEPT')
