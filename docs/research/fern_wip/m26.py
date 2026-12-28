import re,os
S=os.environ['S']
from k3 import *
exec(open(S+'/m25.py').read().split("CP=[")[0].split("print('-----')")[1])
print('-----')
a='00c36454'
fs=[];D=[]
DR={'d0':'*%s.p','d1':'dv(%s)','d2':'dr(%s)','d3':'*gp(%s)','d4':'*gr(%s)'}
NE={'n0':'%s.p != b.p','n1':'nv(%s, b)','n2':'nr(%s, b)','n3':'!ev(%s, b)','n4':'!er(%s, b)','n5':'gp(%s) != gp(b)','n6':'!ev(b, %s)'}
IN={'i0':'++%s.p','i1':'ir(%s)','i2':'ia(%s, 1)','i3':'%s = ip(%s, 1)','i4':'io(%s)','i5':'%s.p += 1','i6':'%s.p = gp(%s) + 1','i7':'%s.p = %s.p + 1','i8':'%s = It(%s.p + 1)'}
HP="""    static const T& dv(It x) { return *x.p; }
    static const T& dr(const It& x) { return *x.p; }
    static T* gp(It x) { return x.p; }
    static T* gr(const It& x) { return x.p; }
    static bool nv(It x, It y) { return x.p != y.p; }
    static bool nr(const It& x, const It& y) { return x.p != y.p; }
    static bool ev(It x, It y) { return x.p == y.p; }
    static bool er(const It& x, const It& y) { return x.p == y.p; }
    static It& ir(It& x) { ++x.p; return x; }
    static It& ia(It& x, int n) { x.p += n; return x; }
    static It ip(It x, int n) { x.p += n; return x; }
    static It io(It& x) { It t = x; ++x.p; return t; }
"""
for (dk,dd),(nk,nn),(ik,ii),c,ps in itertools.product(DR.items(),NE.items(),IN.items(),(0,1),('(It a, It b, T* d)','(It a, const It& b, T* d)')):
    v='c' if c else 'a'
    q=lambda t:t.replace('%s',v)
    f=HP+'    GV_AI static T* z%s { %sfor (; %s; %s, ++d) construct(d, %s); return d; }\n'%(ps,'It c = a; ' if c else '',q(nn),q(ii),q(dd))
    h=H.replace('    static T* base(',f+'    static T* base(',1).replace('fn_00c33108','fn_00c3165c').replace(c0,'l = z(It(r.f), It(r.l), f);')
    fs.append(h+'struct E { u16 a, b; };\nstruct Y { E* a; E* b; E* c; };\nstruct X { Y y; Vec<E> v; };\nextern "C" void fn_%s(X* p, const X& o) { new (p) X(o); }\n'%a); D.append((dk,nk,ik,c,ps))
r=go(a,fs,D=30,out=S+'/h_%s.cpp'%a); print(D[r[1]])
