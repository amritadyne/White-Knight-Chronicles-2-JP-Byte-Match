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
INC={'j0':'V.p = gp(V) + 1','j1':'V.p = gr(V) + 1','j2':'T* t = V.p; V.p = t + 1','j3':'V = ip(V, 1)','j4':'V.p = gp(V); ++V.p','j5':'V.u = V.u + sizeof(T)','j6':'V = It(gp(V) + 1)','j7':'V.p = nx(V.p)','j8':'V.p = nx(gp(V))','j9':'V.u += sizeof(T)','k0':'V.p = &V.p[1]','k1':'V.p = gp(V) - -1','k2':'It t = V; V.p = t.p + 1','k3':'It t = V; ++t.p; V = t','k4':'It t(V.p + 1); V = t','k5':'V.p = nx2(V)'}
HP+="    static T* nx(T* q) { return q + 1; }\n    static T* nx2(It q) { return q.p + 1; }\n"
LP=['for (; N; ) { T* t0 = V.p; construct(d, R); V.p = t0 + 1; ++d; }','for (; N; ++d) { It t0 = V; construct(d, R); V.p = t0.p + 1; }','for (; N; ++d) { T* t0 = V.p; T* t1 = V.p; construct(d, *t1); V.p = t0 + 1; }','for (; N; ++d) { It t0 = V; construct(d, *t0.p); ++t0.p; V = t0; }','for (; N; ++d) { It t0 = V; ++t0.p; construct(d, R); V = t0; }','for (; N; ++d) { T* t0 = V.p + 1; construct(d, R); V.p = t0; }','for (; N; ++d) { const T& q0 = *V.p; construct(d, q0); V.p++; }','for (; N; ++d) { const T& q0 = R; T* t0 = V.p; construct(d, q0); V.p = t0 + 1; }']
INC={'j':''}
for (ik,ii),(nk,nn),(dk,dd),l,c,ps in itertools.product(INC.items(),list(NE.items()),DR.items(),LP,(0,1),('(It a, It b, T* d)',)):
    if nk in('n3','n4','n6'): continue
    v='c' if c else 'a'
    q=lambda t:t.replace('%s',v)
    f=HP+'    GV_AI static T* z%s { %s%s return d; }\n'%(ps,'It c = a; ' if c else '',l.replace('N',q(nn)).replace('R',q(dd)).replace('I;',ii+';').replace('V',v))
    h=H.replace('    static T* base(',f+'    static T* base(',1).replace('fn_00c33108','fn_00c3165c').replace(c0,'l = z(It(r.f), It(r.l), f);')
    fs.append(h+'struct E { u16 a, b; };\nstruct Y { E* a; E* b; E* c; };\nstruct X { Y y; Vec<E> v; };\nextern "C" void fn_%s(X* p, const X& o) { new (p) X(o); }\n'%a); D.append((ik,nk,dk,l,c))
print(len(fs));r=go(a,fs,D=26,out=S+'/h_%s.cpp'%a); print(D[r[1]])
