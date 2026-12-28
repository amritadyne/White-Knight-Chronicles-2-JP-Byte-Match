from co10 import *
from ms import *
if __name__=='__main__':
  J=[(m10(A,B,C_,k,va=va,vc=vc,cm=cm),A+B+C_+k+va+vc+str(i)) for A in '0cb' for B in ('0','c','b') for C_ in '0cb' for k in '012' for va in '01' for vc in '01' for i,cm in enumerate(('c <= %s','%s >= c'))]
  s=evm(J,top=14,out='co11'); msd(s)
