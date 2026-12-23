import sys,os; sys.path.insert(0,os.environ['S'])
src=open(os.environ['S']+'/t4.py').read().split('D={}')[0]; exec(src)
D={}
E='__builtin_fabsf(hk_elem(hk_dot3(q, q), 0) - 1.0f) < eps'
H='struct HB { char m; inline HB() {} inline HB(bool b) { m = b; } inline operator bool() const { return m != 0; } inline bool val() const { return m; } };\n'
OK={'hb':'static inline HB ok(const vf4& q) { return HB(I(0) && I(1) && I(2)); }','b':'static inline bool ok(const vf4& q) { return I(0) && I(1) && I(2); }','b2':'static inline bool ok(const vf4& q) { if (I(0) && I(1) && I(2)) return true; return false; }','b3':'static inline bool ok(const vf4& q) { bool r = I(0); r = r && I(1); r = r && I(2); return r; }','loop':'static inline bool ok(const vf4& q) { for (int i = 0; i < 3; i++) if (!I(i)) return false; return true; }','hb3':'static inline HB ok(const vf4& q) { if (!I(0)) return HB(false); if (!I(1)) return HB(false); if (!I(2)) return HB(false); return HB(true); }'}
B={'and':'return HB(ok(q) && E);','tern':'return ok(q) ? HB(E) : HB(false);','tern2':'return HB(ok(q) ? E : false);','neg':'if (!ok(q)) return HB(false); return HB(E);','rr':'HB r = ok(q); if (r) r = HB(E); return r;','else':'if (ok(q)) { return HB(E); } else { return HB(false); }','out':'HB r; if (ok(q)) r = HB(E); else r = HB(false); return r;','out2':'HB r; if (ok(q)) { r.m = E; return r; } r.m = 0; return r;','init':'HB r(false); if (ok(q)) r = HB(E); return r;','b':'bool r = ok(q); if (r) { bool s = E; return HB(s); } return HB(false);','e1':'if (ok(q)) { float l = hk_elem(hk_dot3(q, q), 0); return HB(__builtin_fabsf(l - 1.0f) < eps); } return HB(false);',
 'neg2':'if (!ok(q)) { return false; } return E;','neg3':'if (!ok(q)) goto no; return HB(E); no: return HB(false);','imp':'return ok(q) && E;','ntern':'return !ok(q) ? HB(false) : HB(E);','ge':'if (ok(q)) return HB(!(X >= eps)); return HB(false);','ge2':'if (ok(q)) { if (!(X < eps)) return HB(false); return HB(true); } return HB(false);'}
for a in OK:
  for b in B:
    t='#include "wkc2_vmath.h"\n'+H+OK[a]+'\nextern "C" HB fn_00c8e314(const vf4& q, float eps) {\n    '+re.sub(r'\bE\b',E,B[b]).replace('X',E[:-6])+'\n}\n'
    D[a+'_'+b]=re.sub(r'I\((\w)\)',r'((((const u32*)&q)[\1] & 0x7f800000) != 0x7f800000)',t)
print(len(D)); print(run(0xc8e314,D))
