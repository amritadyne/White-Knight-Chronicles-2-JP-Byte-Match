import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/r.py').read().split("# roundf")[0])
D0=D
O=[]
for sg,ot,ii,pt in itertools.product(['sg2'],['z = ex == ey ? 1.0f : 0.0f;','if (ex == ey) z = 1.0f; else z = 0.0f;'],['i = ((u16*)&y)[0] & 0x8000 ? 8 : 0; if (((u16*)&x)[0] & 0x8000) i ^= 6;','i = ((Fv*)&y)->w[0] & 0x8000 ? 8 : 0; if (((Fv*)&x)->w[0] & 0x8000) i |= 6;','i = sg3(y) ? 8 : 0; if (sg3(x)) i ^= 6;','i = -(((u16*)&y)[0] >> 15) & 8; if (((u16*)&x)[0] & 0x8000) i |= 6;','i = -(((u16*)&y)[0] & 0x8000) >> 28 & 8; if (((u16*)&x)[0] & 0x8000) i |= 6;'],['u16 i;','u32 i;','int i;']):
    O.append(pt+' float z; short ex = fn_00a791d4(&x); short ey = fn_00a791d4(&y); if (ex <= 0 && ey <= 0) { i = 0; if (sg1(y)) { y = -y; i = 8; } if (sg1(x)) { x = -x; i ^= 6; } if (x < y) { i ^= 2; z = x / y; } else z = ex == 0 ? 0.0f : y / x; } else if (ey == 2) return y; else if (ex == 2) return x; else { '.replace('sg1',sg)+ot+' '+ii+' if (ey == 1) i ^= 2; } return fn_00a79020(z, i);')
G('00a778a0',D,'float f(float y, float x)','_Z1fff',O)
O=[]
for ty,c1,c2,pt in itertools.product(['u16','int','u32'],['i','(short)i','(u16)i'],['(i ^ 2) & 10','(u16)(i ^ 2) & 10'],['short','int','u16']):
    D=D0.replace('fn_00a79020(float, u16)','fn_00a79020(float, %s)'%pt)
    O.append(D+'float f(float x) { '+re.sub(r'\bRT\b',fl('3f3504f3'),'switch (fn_00a791d4(&x)) { case 0: case 2: return x; default: { TY i = 0; float y = x; if (y < 0.0f) { y = -y; x = y; i = 8; } if (y <= RT) return fn_00a79020(y / fn_00a78b30((1.0f - y) * (y + 1.0f)), C1); else if (y <= 1.0f) return fn_00a79020(fn_00a78b30((1.0f - y) * y + (1.0f - y)) / x, C2); else { fn_00a79240(0x20000000); return nan_.f; } } }'.replace('TY',ty).replace('C1',c1).replace('C2',c2))+' }\n// as ._Z1ff 00a77768\n')
go('00a77768',O)
O=[]
D=D0+'static inline float rt(float x) { float r; __asm__ ("fsqrts %0,%1" : "=f"(r) : "f"(x)); return r; }\n'
for ty,x,y in itertools.product(['u32','u16','int'],['','v'],['i = 2; if (x < 0.0f) { y = -x; i = 4; }','if (x < 0.0f) { y = -x; i = 4; } else i = 2;']):
    O.append(D+'float f(float x) { '+re.sub(r'\bRT\b',fl('3f3504f3'),'TY i; float y = x; if (x == x) { II if (y <= RT) y = fn_00a79020(y / rt((1.0f - y) * (y + 1.0f)), i & 6); else if (y <= 1.0f) y = fn_00a79020(rt((1.0f - y) * y + (1.0f - y)) / y, (i ^ 2) & 6); else { fn_00a79240(0x20000000); y = nan_.f; } } return y;'.replace('II',y).replace('TY',ty))+' }\n// as ._Z1ff 00a77688\n')
go('00a77688',O)
