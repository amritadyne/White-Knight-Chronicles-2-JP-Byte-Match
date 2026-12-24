import sys,os,itertools,re
import nj4; from nj4 import *
O['mc']=[O['mc'][1],O['mc'][0],O['mc'][4]]; O['mx']=[O['mx'][1],O['mx'][0]]
del O['cp'],O['nc']
O['ex']=['bs(fmt)','bs2(fmt)','INL','bs3(fmt)','bs4(fmt)']
O['bd']=['u32 e = BS; t += CQ ? A * B * e : w * h * k;','u32 e = BS; if (CQ) t += A * B * e; else t += k * (w * h);','u32 e = BS; if (CQ) t += A * e * B; else t += k * (w * h);','u32 e = cz(w, h, fmt); if (!CQ) e = k * (w * h); t += e;','u32 e = cz(w, h, fmt); u32 g = k * (w * h); t += CQ ? e : g;','t += sz(w, h, fmt, k);','u32 e = k * (w * h); if (CQ) e = cz(w, h, fmt); t += e;','u32 e = cz(w, h, fmt); if (CQ) t += e; else t += k * (w * h);','u32 e = cz(w, h, fmt); if (!CQ) t += k * (w * h); else t += e;','u32 e = A * B * BS; t += CQ ? e : k * (w * h);']
O['cz']=['return A * B * bs(f);','switch (f) { case 134: return A * B * 8; case 135: return A * B * 16; case 136: return A * B * 16; } return 0;','if (f == 134) return A * B * 8; if (f == 135) return A * B * 16; if (f == 136) return A * B * 16; return 0;','u32 r = 0; if (f == 134) r = A * B * 8; else if (f == 135) r = A * B * 16; else if (f == 136) r = A * B * 16; return r;','if (f == 134) return A * B * 8; if (f == 135) return A * B * 16; if (f == 136) return B * 16 * A; return 0;','u32 r = 0; if (f == 136) r = B * 16 * A; else if (f == 135) r = A * B * 16; else if (f == 134) r = A * B * 8; return r;','u32 r; if (f == 134) r = 8; else if (f == 135) r = 16; else if (f == 136) r = 16; else r = 0; return A * (B * r);']
BS='''static inline u32 bs(u8 f) { switch (f) { case 134: return 8; case 135: return 16; case 136: return 16; } return 0; }
static inline u32 bs2(u8 f) { if (f == 134) return 8; else if (f == 135) return 16; else if (f == 136) return 16; return 0; }
static inline u32 bs3(u8 f) { if (f == 136) return 16; if (f == 135) return 16; if (f == 134) return 8; return 0; }
static inline u32 bs4(u8 f) { return f == 134 ? 8 : f == 135 ? 16 : f == 136 ? 16 : 0; }
'''
def build(o):
  A,B=o['ab'].split('|'); sb=lambda s:re.sub(r'\bA\b',lambda m:'('+A+')',re.sub(r'\bB\b',lambda m:'('+B+')',s))
  bs=o['ex'] if o['ex']!='INL' else '(fmt == 134 ? 8 : (fmt == 135 || fmt == 136) ? 16 : 0)'
  b='u32 t = 0; %s %s { %s %s } return t;'%(o['kp'] if o['kp']!='LATE' else '',o['lp'],o['mc'],sb(o['bd']).replace('CQ','('+o['cq']+')').replace('BS',bs))
  if o['kp']=='LATE': b=b.replace(o['mc'],o['mc']+' u32 k = bp(fmt);')
  if o['es']=='E0': b='if (!s) { %s } return 0;'%b
  else: b=o['es']+' '+b
  return SA+'template <class T> static inline const T& mx(const T& a, const T& b) { return %s; }\nstatic inline bool cm(u8 f) { return f >= 134 && f <= 136; }\nstatic inline bool cm2(u8 f) { switch (f) { case 134: case 135: case 136: return true; } return false; }\n'%o['mx']+BS+'static inline u32 cz(u32 w, u32 h, u8 f) { %s }\nstatic inline u32 sz(u32 w, u32 h, u8 f, u32 k) { u32 e = cz(w, h, f); if (cm(f)) return e; return k * (w * h); }\n'%sb(o['cz'])+o['bk'].replace('X2',x2).replace('X4',x4)+'\nu32 f(u32 w, u32 h, u8 n, u8 fmt, bool s) { '+b+' }'
if __name__=='__main__':
  alt('00b76f0c','jjhhb',build,O,rounds=8,pairs=120,seed=3)
