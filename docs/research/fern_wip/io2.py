from io1 import *
b=t.replace('virtual void v13(); virtual float ha','virtual void v13(); virtual void v14(); virtual float ha')
MX=re.search(r'static inline float mx2.*?\n',b).group(0)
MXs=['static inline float mx2(float a, float b) { return __fsel(a - b, a, b); } static inline float mn2(float a, float b) { return __fsel(a - b, b, a); }\n','static inline float mx2(float a, float b) { return (float)__fsel((double)(a - b), (double)a, (double)b); } static inline float mn2(float a, float b) { return (float)__fsel((double)(a - b), (double)b, (double)a); }\n','static inline float mx2(double a, double b) { return __fsel(a - b, a, b); } static inline float mn2(double a, double b) { return __fsel(a - b, b, a); }\n']
C0='m_10 = o->m_10; m_14 = o->m_14; m_6c = o->fl(); m_20 = o->m_20; m_30 = o->m_30; m_40 = o->m_40; m_50 = o->m_50; m_18 = o->m_18;'; assert C0 in b
C1=[C0.replace('m_6c',x+' m_6c') for x in ('m_1d = true;','m_1d = hkBool(true);')]+[C0.replace('m_14 = o->m_14;','m_1d = true; m_14 = o->m_14;'),C0.replace('m_10 = o->m_10; m_14 = o->m_14; m_6c = o->fl(); m_20 = o->m_20; m_30 = o->m_30; m_40 = o->m_40; m_50 = o->m_50; m_18 = o->m_18;','m_10 = o->m_10; m_14 = o->m_14; m_1d = true; m_6c = o->fl(); m_18 = o->m_18; m_20 = o->m_20; m_30 = o->m_30; m_40 = o->m_40; m_50 = o->m_50;')]
HF=['Hf() : Sh(13), m_1d(true) {}','Hf() : Sh(13) {}']
hk='bool m_1d'
FL=['hkBool m_1c, m_1d;','hkBool m_1c; char m_1d;','hkBool m_1c; u8 m_1d;','hkBool m_1c; bool m_1d;']
LI=['float lo = 3.4e38f, hi = -3.4e38f;','float hi = -3.4e38f, lo = 3.4e38f;','float lo = -3.4e38f; float hi = 3.4e38f;']
HL=['hi = mx2(h, hi); lo = mn2(h, lo);','lo = mn2(h, lo); hi = mx2(h, hi);','hi = mx2(hi, h); lo = mn2(lo, h);','lo = mn2(lo, h); hi = mx2(hi, h);']
W0='m_60[z * m_10 + x] = cp(o->ha(x, z));'
WW=[W0,'m_60[x + z * m_10] = cp(o->ha(x, z));','{ const float h = o->ha(x, z); m_60[z * m_10 + x] = cp(h); }','sv(x, z, o->ha(x, z));','m_60[ix(x, z)] = cp(o->ha(x, z));','{ u16& r = m_60[z * m_10 + x]; r = cp(o->ha(x, z)); }','{ u16& r = m_60[x + z * m_10]; r = cp(o->ha(x, z)); }']
cp='u16 cp(float h) const { return (u16)(int)((h - m_70) / m_74); }'
CP=[cp,'u16 cp(float h) const { const float v = (h - m_70) / m_74; return (u16)(int)v; }','u16 cp(float h) const { return (u16)((h - m_70) / m_74); }','u16 cp(float h) const { return (u16)(u32)((h - m_70) / m_74); }']
b=b.replace(cp,cp+' int ix(int x, int z) const { return z * m_10 + x; } void sv(int x, int z, float h) { m_60[z * m_10 + x] = cp(h); }')
if __name__=='__main__':
  s=cds('00de0408',b,[('mx',MX,MXs),('c',C0,C1),('hf',HF[0],HF[1:]),('fl',FL[0],FL[1:]),('li',LI[0],LI[1:]),('hl',HL[0],HL[1:]),('w',W0,WW[1:]),('cp',cp+' int',[x+' int' for x in CP[1:]])],secs=95,out='hp/io2'); show(s,w=150); raw(s,n=0,m=40)
