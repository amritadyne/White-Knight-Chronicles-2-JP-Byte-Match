from gt import *
import itertools
exec(open(S+'/g28.py').read().split("C=[")[0].split("V('00e03570',O,show=900)")[1].join(["G='/home/user/land/src/game/'\n",""]))
T0='struct hkTransform { hkVector4 c[4]; };'; assert T0 in u
H1='struct hkRotation { hkVector4 c[3]; hkVector4& col(int i) { return c[i]; } const hkVector4& col(int i) const { return c[i]; } %s }; struct hkTransform { hkRotation r; hkVector4 t; %s hkVector4& tr() { return t; } const hkVector4& tr() const { return t; } }; '
RO=['','hkRotation& operator=(const hkRotation& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; return *this; }','hkRotation& operator=(const hkRotation& o) { col(0) = o.col(0); col(1) = o.col(1); col(2) = o.col(2); return *this; }','hkRotation& operator=(const hkRotation& o) { hkVector4 a = o.c[0], b = o.c[1], d = o.c[2]; c[0] = a; c[1] = b; c[2] = d; return *this; }']
TO=['','hkTransform& operator=(const hkTransform& o) { r = o.r; t = o.t; return *this; }','hkTransform& operator=(const hkTransform& o) { t = o.t; r = o.r; return *this; }']
O=[]; lab=[]
for r,tt,p in itertools.product(RO,TO,['t->tr = xf; const hkVector4& position = xf.t; hkTransform& tr = t->tr;','const hkVector4& position = xf.t; t->tr = xf; hkTransform& tr = t->tr;','hkTransform& tr = t->tr; tr = xf; const hkVector4& position = xf.tr();']):
    O.append(u.replace(a,p).replace(T0,H1%(r,tt)).replace('return t.c[3];','return t.t;')); lab.append((r[:70],tt[:60],p[:20]))
for p in ['t->tr = xf; const hkVector4& position = xf.c[3]; hkTransform& tr = t->tr;','const hkVector4& position = xf.c[3]; t->tr = xf; hkTransform& tr = t->tr;']:
    for m in ['','hkTransform& operator=(const hkTransform& o) { c[0] = o.c[0]; c[1] = o.c[1]; c[2] = o.c[2]; c[3] = o.c[3]; return *this; }','hkTransform& operator=(const hkTransform& o) { for (int i = 0; i < 4; i++) c[i] = o.c[i]; return *this; }','hkVector4& col(int i) { return c[i]; } const hkVector4& col(int i) const { return c[i]; } hkTransform& operator=(const hkTransform& o) { col(0) = o.col(0); col(1) = o.col(1); col(2) = o.col(2); col(3) = o.col(3); return *this; }']:
        O.append(u.replace(a,p).replace(T0,'struct hkTransform { hkVector4 c[4]; %s };'%m)); lab.append((p[:20],m[:150]))
V('00e6c6a8',O,show=900)
