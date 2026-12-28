from hv1 import *; import gmk,itertools
s=open(S+'/x9_00f6c15c.cpp').read(); s='#include "wkc2.h"\n'+s if 'wkc2.h' not in s else s
if '// as' not in s: s+='\n// as ._ZN2RUC1ERK2Cn 00f6c15c\n'
init('00f6c15c',s)
i=s.index('RU::RU(const Cn& c) {'); e=s.index('}',i)+1
st=['m_16 = *(const Bl*)&c;','m_144 = 0;','m_148 = 0;','m_160 = c.m_48;','m_176 = 0;','m_180 = 0;','m_192.z();','m_208.z();','m_224.z();']
print(re.findall(r'struct hkBool[^\n]*',s)[:2])
ty={'hkBool':'hkBool m_180;','u8':'u8 m_180;','bool':'bool m_180;','s8':'s8 m_180;','char':'char m_180;','bf':'u8 m_180 : 8;','en':'struct E8_ { s8 v; void operator=(int k) { v = (s8)k; } } m_180;','vol':'struct E9_ { u8 v; void operator=(const u8& k) { v = k; } } m_180;','bo':'struct Eb_ { u8 v; void operator=(bool k) { v = k; } } m_180;','bc':'struct Ec_ { u8 v; Ec_() {} Ec_(bool k) : v(k) {} } m_180;'}
J=[]
def orders():
  yield list(range(9))
  for a in range(1,9):
    for b in range(1,9):
      if a!=b: q=list(range(9)); q.insert(b,q.pop(a)); yield q
for k,v in ty.items():
  for q in {tuple(x) for x in orders()}:
    x=[st[y] for y in q]
    if k=='hkBool': x=[y.replace('m_180 = 0','m_180 = hkBool(false)') if 1 else y for y in x]
    if k=='bc': x=[y.replace('m_180 = 0','m_180 = false') for y in x]
    J.append((s[:i].replace('hkBool m_180;',v)+'RU::RU(const Cn& c) { '+' '.join(x)+' }'+s[e:],(k,q)))
print(len(J))
ev(J,out='hp/jg1',top=5); raw(open(S+'/hp/jg1.cpp').read(),n=1,m=50)
