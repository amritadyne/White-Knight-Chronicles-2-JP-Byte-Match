import sys,os,itertools,re
import ni9; from ni9 import *
b1=ni9.build
O['ty']=['DD','DT','TD','VV','TT']
O['bs']=['if (q) { z = (Dz*)q; s.cf = q->b5; } else s.cf = 16; Dz* p = z;','B* p = z; if (q) { p = q; s.cf = q->b5; } else s.cf = 16;','if (q) { s.cf = q->b5; } else { s.cf = 16; q = z; } B* p = q;','if (q != 0) { z = (Dz*)q; s.cf = q->b5; } else { s.cf = 16; } Dz* p = z;']
O['tg']=['A','B','C','D','E','F','G']
O['lw']=O['lw']+['const u32 lw = 31 - __cntlzw((u16)s->w); const u32 lh = 31 - __cntlzw((u16)s->h); u32 fm','u16 w_ = s->w, h_ = s->h; u32 lw = 31 - __cntlzw(w_); u32 lh = 31 - __cntlzw(h_); u32 fm']
TGS={'A':'B* q; if (c0) { q = c0; s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else { q = c1; if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } }',
'B':'B* q = c0; if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else { if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } q = c1; }',
'C':'B* q; if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } q = c0; } else if (c1) { s.ct = 2; q = c1; } else { if (c0 || c1 || c2 || c3) return; s.ct = 0; q = c1; }',
'D':'if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } B* q = c0 ? c0 : c1;',
'E':'if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } B* q; if (c0) q = c0; else q = c1;',
'F':'if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } B* q = pk(c0, c1);',
'G':'if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } Hd q_(c0); if (!q_.ok()) q_ = Hd(c1); B* q = q_.p;'}
import ni8
def build(o):
  o=dict(o); k=o['tg']; o['tg']='s.ct = X'
  t=b1(o); assert ni8.TG in t
  ty=o['ty']
  x=TGS[k]
  t=t.replace(ni8.TG,x)
  t=t.replace('static inline B* pk(','struct Hd { B* p; inline Hd(B* a) : p(a) {} inline bool ok() const { return p != 0; } };\nstatic inline B* pk(')
  return t
O={k:v for k,v in O.items() if k in('ty','bs','tg','lw','y','ini','st','a','lp','en','dz','le','zi')}
D=dict(sig='RT* t',cs=ni8.O['cs'][0],li=ni8.O['li'][0],pp='a')
if __name__=='__main__':
  alt('00b8313c','P2RT',lambda o:build(dict(D,**o)),O,rounds=8,pairs=130)
