import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
x='_01026c7c'; b=open(S+'/w48_01026e74.cpp').read(); J1=[(b,'b')]; J2=[(b,'b')]
c='!(this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0)'; assert c in b
A=['this->egptr() <= this->gptr()','!(this->gptr() < this->egptr())','this->gptr() >= this->egptr()']; B=['this->gptr() != &mc','&mc != this->gptr()']; D=['way != 1']; E=['cvt != 0','cvt','!(cvt == 0)']
for q in itertools.product(A,B,D,E): J1.append((b.replace(c,' || '.join(q)),q))
J1.append((b.replace('if (%s) ; else --off;'%c,'if (this->egptr() <= this->gptr() || this->gptr() != &mc) ; else if (way == 1 && cvt == 0) --off;'),'e1'))
J1.append((b.replace('if (%s) ; else --off;'%c,'if (this->gptr() < this->egptr() && this->gptr() == &mc) { if (way != 1 || cvt != 0) ; else --off; }'),'e2'))
M='if (fi == 0 || !this->endw()'; 
S0='st = p.st; this->rback(); return Ps@(st, fp);'.replace('@',x); print(S0 in b, 'st = p.st; rback();' in b)
P=[('Mb@ st;','Mb@ st;')]
import re
i=b.index('::seekpos('); print(b[i-60:i+420])
r=run('01026e74','_ZN11Fb_01026c7cIcE7seekoffEiii',J1,['-O2']); print([(q[0],J1[q[2]][1]) for q in r][:10])
