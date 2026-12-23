import sys
from common import *
import lift as L,struct,traceback
o=Original();F=load_functions();AR=L.arity_finder(o,F)
old=L.Fail.__init__
def init(self,*a):
    Exception.__init__(self,*a)
    f=sys._getframe(1); c=f
    while c and 'self' not in c.f_locals: c=c.f_back
    s=c.f_locals['self'] if c else None
    while c and not hasattr(s,'cur'): c=c.f_back; s=c.f_locals.get('self') if c else None
    if s is not None: print('  FAIL',a,'at %x'%(s.address+4*s.cur),f.f_lineno)
L.Fail.__init__=init
for x in sys.argv[1:]:
    a=int(x,16); n=F[a]; print(x); L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n)),AR)
