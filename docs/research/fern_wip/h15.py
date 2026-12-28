from h12 import *
def sig(O): return ([i for i,x in enumerate(O) if re.match(r'stb r\d+,(172|144)\(r1\)',x)],sum(x=='bl' for x in O),len(O))
if __name__=='__main__':
  J=[(ap(bc,ws(n,k)),'n%dk%d'%(n,k)) for n in (12,30,80) for k in range(1,14)]
  R=ev(J,out='gw15'); seen={}
  for (s,nm),r in zip(J,R):
    if r[:2] not in seen and r[0]<9999: seen[r[:2]]=1; print(r,sig(O_(s)))
  print(sig(T_()))
