from co4 import *
b_=SIG['v'][0]+'\n  '+DC_[0]+'\n  if (l2[-1] != 0) { s.assign(f2, l2); f2 = s.cstr(); }\n  '+LL[0].replace('@',EX[0][0])+'\n}\n'
def m5(l,c,r,ft): return (HP+b_+FT[ft].replace('@@',lv(l,c))).replace(RO,RZ[r])
if __name__=='__main__':
  J=[(m5(l,c,r,ft),l+c+r+ft) for l in LV for c in CM for r in RZ for ft in FT if c=='7' or r in 'fgk']
  R=ev(J,out='co5',top=6)
  d=defaultdict(list)
  for x in R: 
    d[(x[0],x[1])].append(x[2])
  for k in ('a700','a1f0'): 
    s=m5(*k); print('====',k,len(O_(s))); show(s,w=120)
