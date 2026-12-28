from h15 import *
TW=rp(('#define XS_TDW 1','#define XS_TDW 3'))
if __name__=='__main__':
  J=[(ap(bc,TW,ws(n,k)),'n%dk%d'%(n,k)) for n in (6,12,30,80) for k in range(1,26)]
  def one(j):
    O=O_(j[0]); return (sig(O),(cnt(nz(T_()),nz(O)),cnt(T_(),O)),j[1]) if O else None
  with ThreadPoolExecutor(4) as p: R=[x for x in p.map(one,J) if x]
  d=defaultdict(list)
  for x in R: d[str(x[0])+str(x[1])].append(x[2])
  for k in sorted(d,key=lambda k:len(d[k])): print(k,len(d[k]),d[k][:4])
