import sys,os,itertools,re
import ng5; from ng5 import *
from alt import alt
x2='case 130: case 131: case 132: case 139: case 143: case 146: case 147: case 148: case 151: case 152: case 153: case 157:'
x4='case 133: case 144: case 145: case 149: case 156: case 158: case 159: case 173: case 174:'
O={'mx':['a > b ? a : b','a < b ? b : a','(a > b) ? a : b'],
'mc':['w = mx(w >> 1, 1u); h = mx(h >> 1, 1u);','w = mx(1u, w >> 1); h = mx(1u, h >> 1);','w >>= 1; h >>= 1; w = mx(w, 1u); h = mx(h, 1u);','w = mx<u32>(w >> 1, 1); h = mx<u32>(h >> 1, 1);','w = mx(w / 2, 1u); h = mx(h / 2, 1u);'],
'lp':['for (u32 i = 1; i < n; i++)','for (int i = 1; i < n; i++)','for (u8 i = 1; i < n; i++)','u32 m = n; for (u32 i = 1; i < m; i++)'],
'nc':['t += k * (w * h);','t += w * h * k;','t += k * w * h;','t += (w * h) * k;'],
'cp':['switch (fmt) { case 134: t += A * B * 8; break; case 135: t += A * B * 16; break; case 136: t += A * B * 16; break; }','switch (fmt) { case 134: t += A * B * 8; break; case 135: case 136: t += A * B * 16; break; }','if (fmt == 134) t += A * B * 8; else if (fmt == 135) t += A * B * 16; else if (fmt == 136) t += A * B * 16;','switch (fmt) { case 134: t += A * B * 8; break; case 135: t += A * B * 16; break; case 136: t += B * A * 16; break; }','switch (fmt) { case 134: t += A * (B * 8); break; case 135: t += A * (B * 16); break; case 136: t += (B * 16) * A; break; }','switch (fmt) { case 136: t += (B * 16) * A; break; case 135: t += A * (B * 16); break; case 134: t += A * (B * 8); break; }','if (fmt == 136) t += (B * 16) * A; else if (fmt == 135) t += A * (B * 16); else if (fmt == 134) t += A * (B * 8);','if (fmt == 136) t += (B * 16) * A; else if (fmt == 134) t += A * (B * 8); else if (fmt == 135) t += A * (B * 16);'],
'ab':['((w + 3) / 4)|((h + 3) / 4)','((w + 3) >> 2)|((h + 3) >> 2)'],
'cq':['fmt >= 134 && fmt <= 136','cm(fmt)','cm2(fmt)'],
'es':['if (s) return 0;','if (s) return 0; if (n <= 1) return 0;','E0'],
'bk':['static inline u32 bp(u8 f) { switch (f) { X2 return 2; X4 return 4; case 154: return 8; case 155: return 16; case 129: return 1; } return 0; }','static inline u32 bp(u8 f) { u32 r; switch (f) { X2 r = 2; break; X4 r = 4; break; case 154: r = 8; break; case 155: r = 16; break; case 129: r = 1; break; default: r = 0; } return r; }','static inline u32 bp(u8 f) { u32 r = 0; switch (f) { case 129: r = 1; break; case 155: r = 16; break; case 154: r = 8; break; X4 r = 4; break; X2 r = 2; break; } return r; }','static inline u32 bp(u8 f) { switch (f) { case 129: return 1; case 154: return 8; case 155: return 16; X2 return 2; X4 return 4; } return 0; }'],
'kp':['u32 k = bp(fmt);','const u32 k = bp(fmt); u32 q_ = 0;','LATE'],
}
def build(o):
  A,B=o['ab'].split('|')
  b='u32 t = 0; %s %s { %s if (%s) { %s } else { %s } } return t;'%(o['kp'] if o['kp']!='LATE' else '',o['lp'],o['mc'],o['cq'],re.sub(r'\bA\b',A,re.sub(r'\bB\b',B,o['cp'])),o['nc'])
  if o['kp']=='LATE': b=b.replace('{ '+o['nc'],'{ u32 k = bp(fmt); '+o['nc'])
  if o['es']=='E0': b='if (!s) { %s } return 0;'%b
  else: b=o['es']+' '+b
  return 'template <class T> static inline const T& mx(const T& a, const T& b) { return %s; }\nstatic inline bool cm(u8 f) { return f >= 134 && f <= 136; }\nstatic inline bool cm2(u8 f) { switch (f) { case 134: case 135: case 136: return true; } return false; }\n'%o['mx']+o['bk'].replace('X2',x2).replace('X4',x4)+'\nu32 f(u32 w, u32 h, u8 n, u8 fmt, bool s) { '+b+' }'
if __name__=='__main__':
  build0=build; 
  alt('00b76f0c','jjhhb',lambda o:SA+build0(o),O,rounds=6,pairs=120)
