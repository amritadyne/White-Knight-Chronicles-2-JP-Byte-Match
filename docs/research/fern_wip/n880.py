import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n879 import *
C0="while (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {"
I0="gs.insert(o -= *q, 1, ',');"
Q0="if ('\\0' < q[1]) ++q;"
Cs=[C0,"while (*q != (char)127 && '\\0' < *q && (u32)*q < o - sg) {","while ('\\0' < *q && *q != 127 && (u32)*q < o - sg) {",
"while (*q != 127 && *q > 0 && (u32)*q < o - sg) {","while (*q != 127 && '\\0' < *q && *q < (int)(o - sg)) {","while (*q != 127 && '\\0' < *q && (u32)*q + sg < o) {","while (*q != 127 && '\\0' < *q && *q < o - sg) {"]
Is=[I0,"{ u32 k_ = *q; o -= k_; gs.insert(o, 1, ','); }","{ int k_ = *q; o -= k_; gs.insert(o, 1, ','); }","{ const char& k_ = *q; o -= k_; gs.insert(o, 1, ','); }","o -= *q; gs.insert(o, 1, ',');","{ char k_ = *q; o = o - k_; gs.insert(o, 1, ','); }","{ int k_ = ','; gs.insert(o -= *q, 1, k_); }","gs.insert(o -= (int)*q, 1, ',');","gs.insert(o -= (unsigned char)*q, 1, ',');"]
Qs=[Q0,"if (q[1] > 0) ++q;","{ const char* m_ = q + 1; if ('\\0' < *m_) q = m_; }","{ char m_ = q[1]; if ('\\0' < m_) ++q; }","{ const char& m_ = q[1]; if ('\\0' < m_) ++q; }","{ const char* m_ = q; if ('\\0' < *++m_) q = m_; }","{ const char* m_ = q; ++q; if (*q <= '\\0') q = m_; }","{ ++q; if (*q <= '\\0') --q; }","q += '\\0' < q[1];"]
def lp(c,i,q): return "    %s\n      %s\n      %s\n    }\n"%(c,i,q)
if __name__=='__main__':
  J=[]
  for a,c in enumerate(Cs):
   for b,i in enumerate(Is):
    for e,q in enumerate(Qs):
     if (a>0)+(b>0)+(e>0)<=1:
      J.append((fp(OA,31,lambda t:spl(1)(R((W0,lp(c,i,q)))(V['psg'](t)))),'%d%d%d'%(a,b,e)))
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
