from hv1 import *; from cds import *
import re
b=open(S+'/hp/hy14.cpp').read(); init('00cdb170',b); raw(b,n=0,m=26)
ob=b[b.index('void Ow::st('):b.index('\n// as')]; ad=re.search(r' void add\(.*',b).group(0); rm=re.search(r' void rem\(.*?\} \};',b).group(0)
A='void Ow::st(K k, Et* e) {'
L='for (int i = %sgf(o); i != -1; i = %snx(i)) if (%sgv(i) == e) { if (o == k) return; %srem(i, o); break; }'
OB=[]
for t,p in (('','m_20.'),('MM& t = m_20; ','t.'),('MM* const t = &m_20; ','t->')):
  l=L.replace('%s',p)
  for o,ov in (('const K o = e->m_0; ','o'),):
    for lp in (l,l.replace('gv(i) == e','gw(i) == e'),l.replace(p+'gv(i) == e','e == '+p+'gv(i)')):
      for last in ('e->m_0 = k;',):
        OB.append('%s %s%sif (o) { %s }\n  if (k) %sadd(k, e); %s }'%(A,t,o,lp,p,last))
        OB.append('%s %s%sif (o) { %s }\n  if (k) { %sadd(k, e); } %s }'%(A,o,t,lp,p,last))
        OB.append('%s %sm_20.go(k, e, o); %s }'%(A,o,last)); OB.append('%s if (!m_20.g2(k, e)) return; %s }'%(A,last)); OB.append('%s m_20.g3(k, e); }'%A)
        OB.append('%s const K o = e->m_0; if (o) { if (!m_20.g4(o, k, e)) return; } if (k) m_20.add(k, e); e->m_0 = k; }'%A)
OB=list(dict.fromkeys(OB)); l=L.replace('%s','')
ex=''' bool g2(K k, Et* e) { const K o = e->m_0; if (o) { %s } if (k) add(k, e); return true; } void g3(K k, Et* e) { const K o = e->m_0; if (o) { %s } if (k) add(k, e); e->m_0 = k; }
 bool g4(K o, K k, Et* e) { %s return true; }'''%(l.replace('return;','return false;'),l,l.replace('return;','return false;'))
b2=b.replace(rm,rm[:-3]+ex+' };')
ADS=[ad]+[' void add(K k, Et* e) { %s }'%x for x in ('const int f = m_12.get(k, -1); const int i = al(); m_0[i].st(e, f); m_12.ins(k, i);','int f = m_12.get(k, -1); int i = al(); Sl& s = m_0[i]; s.nx = f; s.e = e; m_12.ins(k, i);','Mp& m = m_12; const int f = m.get(k, -1); const int i = al(); m_0[i].st(e, f); m.ins(k, i);')]+[' void add(const K& k, Et* const& e) { const int f = m_12.get(k, -1); const int i = al(); m_0[i].st(e, f); m_12.ins(k, i); }',' void add(K k, Et* e) { const int f = m_12.get(k, -1); const int i = al(); Sl& s = m_0[i]; s.st(e, f); m_12.ins(k, i); }']
sl=[('ob',ob,OB),('ad',ad,ADS)]
RM=[rm.replace(x,y) for x,y in (('const int x = m_0[i].nx; int f;','int f; const int x = m_0[i].nx;'),('void rem(int i, K k)','void rem(const int i, const K k)'),('const int it = m_12.fnd(k); const int j = m_12.gv(it);','Mp& m = m_12; const int it = m.fnd(k); const int j = m.gv(it);'))]
s=cds('00cdb170',b2,sl,secs=80); raw(s,n=0,m=20)
