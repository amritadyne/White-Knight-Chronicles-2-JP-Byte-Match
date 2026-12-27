import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/q.py').read().split("SG=[")[0])
D+='''extern "C" { float fn_00a78b30(float); void fn_00bcdd00_(); short fn_00bcdd00(short*, float*); void fn_00bcdd10(float*, int); short fn_00a790c0(float*, int); short fn_00a78f80(double*); short fn_00a78df4(double*, int); }
extern Fv eps_;
'''
def X(a,sig,m,bs,**k):
    r=[]
    for b in bs:
        for K,h in k.items(): b=re.sub(r'\b%s\b'%K,fl(h),b)
        r.append(b)
    G(a,D,sig,m,r)
# roundf
X('00a78aac','float f(float x)','_Z1ff',['switch (fn_00a791d4(&x)) { case 0: case 1: case 2: break; default: if (x < 0.0f) x -= 0.5f; else x += 0.5f; fn_00a790c0(&x, 0); } return x;','switch (fn_00a791d4(&x)) { case 0: case 1: case 2: return x; default: if (x < 0.0f) x -= 0.5f; else x += 0.5f; fn_00a790c0(&x, 0); return x; }','switch (fn_00a791d4(&x)) { case 0: case 1: case 2: break; default: x = x < 0.0f ? x - 0.5f : x + 0.5f; fn_00a790c0(&x, 0); } return x;'])
# lroundf, lround
for a,ty,t,d,hi,m in (('00a78380','float','fn_00a791d4','fn_00a790c0','2147483647.0f','_Z1ff'),('00a78274','double','fn_00a78f80','fn_00a78df4','2147483647.0','_Z1fd')):
    H='.0f' if ty=='float' else '.0'
    X(a,'int f(%s x)'%ty,m,[('switch (%s(&x)) { case 0: return 0; case 1: case 2: fn_00a79240(0x20000000); return 0; default: if (x < 0.0f) x -= 0.5f; else x += 0.5f; %s(&x, 0); if (x < -2147483648%s || %s < x) fn_00a79240(0x20000000); return (int)x; }'%(t,d,q,hi)) for q in ('.0f','.0')]+[('switch (%s(&x)) { case 0: return 0; case 1: case 2: fn_00a79240(0x20000000); return 0; default: if (x < 0.0f) x -= 0.5f; else x += 0.5f; %s(&x, 0); if (x < -2147483648.0f || %s < x) { fn_00a79240(0x20000000); return (int)x; } return (int)x; }'%(t,d,hi))])
# sqrtf
P=['y = (C1 * x + C2) * x + C3; ','y = (x * C1 + C2) * x + C3; ']
N=['y = y + x / y; y = 0.25f * y + x / y; ','y += x / y; y = 0.25f * y + x / y; ']
X('00a78b30','float f(float x)','_Z1ff',['short e; float y; switch (fn_00bcdd00(&e, &x)) { case 1: if (!%s) return x; break; case 2: case 0: return x; } if (%s) { fn_00a79240(0x20000000); return nan_.f; } if (e & 1) { x += x; --e; } %s%sfn_00bcdd10(&y, e / 2); return y;'%(s,s,p,n) for s in ('sg1(x)','sg2(x)') for p in P for n in N],C1='bdcc5437',C2='3f35d97f',C3='3ec5f06f')
# atan2f
O=[]
for ey,ot,ii in itertools.product(['short ey = fn_00a791d4(&y); short ex = fn_00a791d4(&x);','short ex = fn_00a791d4(&x); short ey = fn_00a791d4(&y);'],['z = ex == ey ? 1.0f : 0.0f;','if (ex == ey) z = 1.0f; else z = 0.0f;'],['i = ((u16*)&y)[0] & 0x8000 ? 8 : 0; if (((u16*)&x)[0] & 0x8000) i ^= 6;','i = sg1(y) ? 8 : 0; if (sg1(x)) i ^= 6;','i = ((u16*)&y)[0] & 0x8000 ? 8 : 0; if (((u16*)&x)[0] & 0x8000) i |= 6;']):
    O.append('u16 i; float z; '+ey+' if (ex <= 0 && ey <= 0) { i = 0; if (sg1(y)) { y = -y; i = 8; } if (sg1(x)) { x = -x; i ^= 6; } if (x < y) { i ^= 2; z = x / y; } else z = ex == 0 ? 0.0f : y / x; } else if (ey == 2) return y; else if (ex == 2) return x; else { '+ot+' '+ii+' if (ey == 1) i ^= 2; } return fn_00a79020(z, i);')
G('00a778a0',D,'float f(float y, float x)','_Z1fff',O)
# asin/acos
O=[]
for a,b in itertools.product(['y = -x','x = -x'],['i ^= 2','i = i ^ 2']):
  for ty in ('u32','u16','int'):
    O.append('switch (fn_00a791d4(&x)) { case 0: case 2: return x; default: { TY i = 0; float y = x; if (y < 0.0f) { y = -y; x = y; i = 8; } if (y <= RT) return fn_00a79020(y / fn_00a78b30((1.0f - y) * (y + 1.0f)), (short)i); else if (y <= 1.0f) return fn_00a79020(fn_00a78b30((1.0f - y) * y + (1.0f - y)) / x, (i ^ 2) & 10); else { fn_00a79240(0x20000000); return nan_.f; } } }'.replace('TY',ty))
X('00a77768','float f(float x)','_Z1ff',O[:3],RT='3f3504f3')
O=['u32 i; float y; if (x != x) y = x; else { if (x < 0.0f) { y = -x; i = 4; } else { y = x; i = 2; } if (y <= RT) y = fn_00a79020(y / __builtin_sqrtf((1.0f - y) * (y + 1.0f)), i & 6); else if (y <= 1.0f) y = fn_00a79020(__builtin_sqrtf((1.0f - y) * y + (1.0f - y)) / y, (i ^ 2) & 6); else { fn_00a79240(0x20000000); y = nan_.f; } } return y;'.replace('u32',t) for t in ('u32','u16','int')]
X('00a77688','float f(float x)','_Z1ff',O,RT='3f3504f3')
