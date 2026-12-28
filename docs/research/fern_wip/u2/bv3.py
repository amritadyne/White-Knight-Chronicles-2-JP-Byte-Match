from bv import *
s=g('00e0a100')
b=s.replace('struct Op;','struct Ob; struct Op { Ob* p; };').replace('Op* o','Op o').replace('PM2Op','X').replace('reEP2OpP2En','reE2OpP2En')
go('00e0a100',[b])
