import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n920 import *
def tq(*x,**k):
  try: return b2(E2['eb'],Q['en'],*x,**k)
  except AssertionError: return None
if __name__=='__main__':
  J=[(tq(C8['d'],LP[k]),'dL'+k) for k in LP]+[(tq(LP[k]),'nL'+k) for k in LP]+[(tq(C8['d'],NN[k]),'d'+k) for k in NN]+[(tq(NN[k]),'n'+k) for k in NN]
  J=[(tq(C8['d']),'0')]+[j for j in J if j[0]]
  show(J[0][0]); grp(ev(J,top=2,out='w_21'))
