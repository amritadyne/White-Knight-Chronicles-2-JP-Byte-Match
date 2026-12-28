from iu2 import *
s=open(S+'/hp/iuc.cpp').read(); init('00e7ca30',s)
x=s.replace('char* beg = dst->bg(); char* out = beg;','char* out = dst->bg();').replace('beg = out = dst->bg();','out = dst->bg();').replace('out - beg','out - dst->bg()'); assert 'beg' not in x
J=[(x,'nobeg'),(x.replace('out = dst->bg(); }','out = dst->bg(); wr++; }').replace('sp = 0; wr++;','sp = 0;'),'wr'),(x.replace('struct Ck {','struct Ck { int us(const char* p) const { return p - (const char*)(this + 1); }',1).replace('out - dst->bg()','dst->us(out)'),'us')]
ev(J,out='hp/iue'); r=open(S+'/hp/iue.cpp').read(); show(r,w=170); raw(r,n=0,m=40)
