from co27 import *
RT_={'0':'\n  return s;\n}','b':'\n  { return s; }\n}','c':'\n  return s; ;\n}'}
ER=HP[HP.index('Bs& erase(u32 off = 0'):]; ER=ER[:ER.index('return *this;\n  }')+len('return *this;\n  }')]
XE={'0':ER,'1':ER.replace('u32 k = m_n - off;\n    if (k < n) n = k;','u32 k = m_n - off; n = k < n ? k : n;'),'2':ER.replace('    if (0 < n) {','    if (n != 0) {'),'3':ER.replace('    if (0 < n) {','    if (!(0 < n)) return *this;\n    {'),'4':ER.replace('if (m_n < off) ((Xb*)this)->xran();','if (off > m_n) ((Xb*)this)->xran();')}
GR='bool grow(u32 n, bool trim = false) { return T::grow(this, n, trim); }'; assert GR in HP
GV={'0':GR,'1':'bool grow(u32 n, bool trim = false) { bool r = T::grow(this, n, trim); return r; }','2':'bool grow(u32 n, bool trim = false) { if (T::grow(this, n, trim)) return true; return false; }'}
if __name__=='__main__':
  J=[]
  for a,e in (('1',1),('1',0),('u',1)):
    for ap in AP:
      for xe in XE:
        for g in GV:
          for d in (0,1):
           for r in 'J':
            s=m24(a,'a','0',e,'uiii','g',r=r,d=d).replace(A0,AP[ap]).replace(ER,XE[xe]).replace(GR,GV[g]); J.append((s,a+str(e)+ap+xe+g+str(d)+r))
  print(len(J)); runj2(J,top=30)
