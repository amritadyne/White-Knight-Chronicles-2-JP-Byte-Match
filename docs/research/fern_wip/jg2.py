from hv1 import *; import gmk,itertools
s=open(S+'/hp/jg1.cpp').read(); init('00f6c15c',s)
i=s.index('RU::RU(const Cn& c) {'); e=s.index('}',i)+1
fs={'m_144':'0','m_148':'0','m_160':'c.m_48','m_176':'0','m_180':'false'}
bd={'m_16':'m_16 = *(const Bl*)&c;','m_144':'m_144 = 0;','m_148':'m_148 = 0;','m_160':'m_160 = c.m_48;','m_176':'m_176 = 0;','m_180':'m_180 = false;'}
z3='m_192.z(); m_208.z(); m_224.z();'
J=[]
for r in range(6):
  for il in itertools.combinations(fs,r):
    for m16 in (0,1):
      L=(['m_16(*(const Bl*)&c)'] if m16 else [])+['%s(%s)'%(k,fs[k]) for k in fs if k in il]
      B=([] if m16 else [bd['m_16']])+[bd[k] for k in ('m_144','m_148','m_160','m_176','m_180') if k not in il]
      for p in (0,1,2):
        zz=[z3,'m_192.z(); m_208.z(); m_224.z();','']
        if p==0: b=' '.join(B)+' '+z3
        elif p==1: b=(B[0] if not m16 else '')+' '+z3+' '+' '.join(B[0 if m16 else 1:])
        else:
          q=[x for x in B if 'm_180' not in x]; b=' '.join(q)+' '+z3+(' m_180 = false;' if len(q)!=len(B) else '')
        J.append((s[:i]+'RU::RU(const Cn& c)'+(' : '+', '.join(L) if L else '')+' { '+b+' }'+s[e:],(m16,il,p)))
        J.append((J[-1][0].replace('hkV m_192, m_208, m_224;','hkV m_192, m_208, m_224;').replace('struct Bl {','struct Bl { Bl() {} Bl(const Bl& o) { cp(*(const Cn*)&o); }'),(m16,il,p,'cc')))
ev(J,out='hp/jg2',top=5); raw(open(S+'/hp/jg2.cpp').read(),n=1,m=50)
