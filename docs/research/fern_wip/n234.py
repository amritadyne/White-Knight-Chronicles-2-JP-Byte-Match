import os,re,sys; S=os.environ['S']; exec(open(S+'/n233.py').read().split("go5('00bb75f4'")[0])
W=[v3]
# all with pf typed F* in the template
TP=v.replace('const Fc_X* pf = fn_00bb0b1c(&c, i);','const F* pf = (const F*)fn_00bb0b1c(&c, i);').replace('pf = ps;','pf = (const F*)ps;').replace('return *(const F*)pf;','return *pf;')
W.append(TP)
W.append(TP.replace('*p = new Cc_X;','*p = new Cc_X(Lf_X("C"));'))
W.append(TP.replace('else { pf = (const F*)ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf); }','else { pf = (const F*)ps; sv = ps; Fc_X* g = (Fc_X*)ps; fn_0102b5c4(g); fn_00bb0aa8(g); }'))
W.append(TP.replace('else { pf = (const F*)ps; sv = ps; fn_0102b5c4(pf); fn_00bb0aa8(pf); }','else { sv = ps; Fc_X* g = (Fc_X*)ps; fn_0102b5c4(g); fn_00bb0aa8(g); pf = (const F*)ps; }'))
W.append(v.replace('return *(const F*)pf;','const F* r = (const F*)pf; return *r;'))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
for k in (0,1,2,4):
  open(S+'/t9_%d.cpp'%k,'w').write((loc.base(1,0,'grow') and '')+'')
import inspect
