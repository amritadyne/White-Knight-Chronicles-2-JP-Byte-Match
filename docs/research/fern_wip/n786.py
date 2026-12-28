import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); import n780; from n785 import W; from n781 import *
b=n780.calls(ch('a','1','0','J',0))[0]
for w in (6,13):
  for n in range(330,420,6):
    c=n780.calls(AI(ch('a','1','0','D',n)).replace('#include "wkc2_xstring.h"',W(w)))[0]; print(w,n,dict(c-b),dict(b-c))
