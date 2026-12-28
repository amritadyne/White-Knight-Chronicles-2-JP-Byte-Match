import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n887 import *
B0=lambda t:ZN(DP['i'](V['psg'](t)))
PQ=R((PP,PV['i']))
s=cc(fp(OA,31,lambda t:PQ(B0(t))).replace('"wkc2_xstring.h"','"%s/hv/my1.h"'%S))
L=s.split('\n'); i=[k for k,l in enumerate(L) if '::fput(' in l and l.endswith('{')][0]
def pm(o):
  x=L[:]; b=L[i+1:i+7]; x[i+1:i+7]=[b[k] for k in o]; return '\n'.join(x)
J=[(pm(o),'p'+''.join(map(str,o))) for o in itertools.permutations(range(6)) if o[0]==0 and o.index(1)<o.index(3)]
EL="    else { gs.insert(e - p + 1, af, '0'); gs.insert(e - p, be, '0'); }"
EV=["    else { u32 x_ = e - p; gs.insert(x_ + 1, af, '0'); gs.insert(x_, be, '0'); }","    else gs.insert(e - p + 1, af, '0').insert(e - p, be, '0');","    else { gs.insert((e - p) + 1, af, '0'); gs.insert((u32)(e - p), be, '0'); }","    else { gs.insert(e + 1 - p, af, '0'); gs.insert(e - p, be, '0'); }","    else { gs.insert(1 + (e - p), af, '0'); gs.insert(e - p, be, '0'); }"]
assert EL in s, [l for l in L if 'af, ' in l]
for k,e in enumerate(EV): J.append((s.replace(EL,e),'e%d'%k))
E1=[l for l in L if "gs.insert(e - p, tr" in l][0]
for k,e in enumerate(["    e = mchr_01040308(p, 'e', n);\n    if (e == 0) gs.appendi(tr, '0'); else gs.insert(e - p, tr, '0');","    if ((e = mchr_01040308(p, 'e', n)) != 0) gs.insert(e - p, tr, '0'); else gs.appendi(tr, '0');"]): J.append((s.replace(E1,e),'f%d'%k))
for n in (1,11,16,21,25,28,30,32,34,37,41): J.append((cc(hsrc('my1',lambda t:PQ(B0(t)),n)),'n%d'%n))
HH=open(S+'/hv/my1.h').read()
for k,(a,b) in enumerate((("T::mov(my() + o + n, my() + o,","T::mov(my() + n + o, my() + o,"),("T::mov(my() + o + n, my() + o,","T::mov(my() + (o + n), my() + o,"),("T::mov(my() + o + n, my() + o,","T::mov(&my()[o] + n, my() + o,"),("T::mov(my() + o + n, my() + o,","T::mov(&my()[o + n], my() + o,"))):
  assert a in HH; open(S+'/hv/mo%d.h'%k,'w').write(HH.replace(a,b)); J.append((s.replace('/hv/my1.h','/hv/mo%d.h'%k),'mo%d'%k))
r=run(AP,YK,J,['-O2']); print([x[:2] for x in r][:50]); open(S+'/w_n3.cpp','w').write(J[r[0][2]][0])
