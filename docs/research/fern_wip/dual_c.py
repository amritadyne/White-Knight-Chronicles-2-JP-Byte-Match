import swd
from swd import *
_n=[9000]
def comp(s,t,f):
  _n[0]+=1; return compf(s,_n[0],t,list(f))[1]
