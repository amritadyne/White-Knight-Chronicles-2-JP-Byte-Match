from co35 import *
if __name__=='__main__':
  J=[]
  for a,q in (('1','a'),('1','b'),('2','b'),('2','e'),('3','e'),('3','b'),('5','a'),('6','a'),('c1','b'),('c2','b'),('c5','b'),('c6','b')):
    for i in 'snp':
      for e in (0,1):
        for t in ('uuuu','uiuu','uuiu','uiii','uuui','uiui','iuuu'):
          for r in '0J': J.append((m24(a,q,i,e,t,'g',r=r),a+q+i+str(e)+t+r))
  J=list({s:(s,k) for s,k in J}.values()); print(len(J)); runj2(J,top=26)
