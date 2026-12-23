import p6m; from p6m import *
C.clear()
C['00e72de8']=[('a',PH['00e72b78'][0][1].replace('00e72b78','00e72de8').replace('push(15)','push(14)').replace('+= 80','+= 64'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(HK); go(a,it,4,50)
