import os,bat,itertools
exec(open(os.environ['S']+'/u2/l.py').read().split("mk('00a6b6dc'")[0])
def G(a,H,sig,mang,bodies): go(a,[H+sig+' { '+b+' }\n// as .%s %s\n'%(mang,a) for b in bodies])
G('00a791d4','','short f(u16* p)','_Z1fPt',[
 'short r; u32 h = p[0] & 0x7f; if ((p[0] & 0x7f80) == 0x7f80) r = (h != 0 || p[1] != 0) ? 2 : 1; else r = ((p[0] & 0xffff7fff) != 0 || p[1] != 0) ? -1 : 0; return r;',
 'if ((p[0] & 0x7f80) == 0x7f80) return (short)((p[0] & 0x7f) != 0 || p[1] != 0 ? 2 : 1); else if ((p[0] & ~0x8000) != 0 || p[1] != 0) return -1; else return 0;',
 'u16 h = p[0]; if ((h & 0x7f80) == 0x7f80) return (short)((h & 0x7f) != 0 || p[1] != 0 ? 2 : 1); else if ((h & ~0x8000) != 0 || p[1] != 0) return -1; else return 0;',
 'short e = (p[0] & 0x7f80) >> 7; short h = p[0] & 0x7f; if (e == 255) return (h != 0 || p[1] != 0) ? 2 : 1; else if ((p[0] & ~0x8000) || p[1]) return -1; return 0;'])
G('00a78f80','','short f(u16* p)','_Z1fPt',[
 'if ((p[0] & 0x7ff0) == 0x7ff0) return (short)((p[0] & 0xf) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0 ? 2 : 1); else if ((p[0] & ~0x8000) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0) return -1; else return 0;',
 'short r; if ((p[0] & 0x7ff0) == 0x7ff0) r = (p[0] & 0xf) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0 ? 2 : 1; else r = (p[0] & ~0x8000) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0 ? -1 : 0; return r;',
 'u16 h = p[0]; if ((h & 0x7ff0) == 0x7ff0) return (short)((h & 0xf) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0 ? 2 : 1); else if ((h & ~0x8000) != 0 || p[1] != 0 || p[2] != 0 || p[3] != 0) return -1; else return 0;'])
P1='''float y; if (x > 0.26794919f) { x = (x * 1.7320508f - 1.0f) / (1.7320508f + x); i |= 1; } if (-EE < x && x < EE) y = x; else { y = x * x; x = (x * (y * 0.5130697f) + x) / ((y * 0.0828f + 0.8485f) * y + 1.0f); }'''
import struct
def fl(h): return repr(struct.unpack('>f',bytes.fromhex(h))[0])+'f'
c=dict(A=fl('3e8930a3'),B=fl('3fddb3d7'),C9=fl('3da9942b'),C8=fl('3f592ab8'),P5=fl('3f03d56a'))
at=[]
for sgn,main,cond in itertools.product(['if (i & 2) x = -x; x += t[(i & 7)]; if (i & 8) x = -x; return x;','if (i & 2) x = -x; x = x + t[i & 7]; return i & 8 ? -x : x;'],
  ['const float g = x * x; x = (x + x * g * P5) / (1.0f + g * (C8 + g * C9));','const float g = x * x; x = (x * g * P5 + x) / ((C9 * g + C8) * g + 1.0f);','float g = x * x; float h = x * g; x = (h * P5 + x) / (g * (g * C9 + C8) + 1.0f);'],['if (-e < x && x < e) ; else','if (!(-e < x && x < e))']):
    b='if (A < x) { x = (x * B - 1.0f) / (B + x); i |= 1; } '+cond.replace('e ','e.f ').replace('e)','e.f)').replace('e)','e)')+' { '+main+' } '+sgn
    for k,v in c.items(): b=b.replace(k,v) if len(k)>1 else __import__('re').sub(r'\b%s\b'%k,v,b)
    at.append(b)
G('00a79020','union Fc { u16 w[2]; float f; }; extern Fc e; extern const float t[8];\n','float f(float x, u32 i)','_Z1ffj',at)
G('00a79020','union Fc { u16 w[2]; float f; }; extern Fc e; static const float t[8] = {0.0f,0.523599f,1.5708f,1.0472f,2,3,4,5};\n','float f(float x, u16 i)','_Z1fft',at)
G('00a79920','struct T { u32 m; double a, b; }; extern T t[5];\n','double f(int m)','_Z1fi',['double r = 0.0; for (int i = 0; i < 5; i++) if (m & t[i].m) r = t[i].a / t[i].b; return r;','double r = 0.0; T* p = t; for (int i = 0; i < 5; i++, p++) if (m & p->m) r = p->a / p->b; return r;'])
G('00a79920','struct T { int m; double a, b; }; extern const T t[5];\n','double f(int m)','_Z1fi',['double r = 0.0; for (int i = 0; i < 5; i++) if ((m & t[i].m) != 0) r = t[i].a / t[i].b; return r;'])
G('00a79998','','int f(u32* p)','_Z1fPj',['union { double d; u64 u; } v; __asm__ volatile ("mffs %0" : "=f"(v.d)); *p = v.u; return 0;','double d; __asm__ volatile ("mffs %0" : "=f"(d)); *p = *(u64*)&d; return 0;'])
G('00a7995c','','int f(const u32* p)','_Z1fPKj',[x+' __asm__ volatile ("mtfsf 255,%0" : : "f"(v.d)); return 0;' for x in ['union { double d; u32 w[2]; u64 u; } v; v.w[0] = -1; v.w[1] = *p; if (*p & 0x20000000) v.w[1] |= 0x400;','union { double d; struct { u32 a, b; } s; u64 u; } v; v.s.a = -1; v.s.b = *p; if (*p & 0x20000000) v.s.b = *p | 0x400;','union { double d; struct { u32 a, b; } s; u64 u; } v; u32 k = *p; v.s.a = -1; v.s.b = k; if (k & 0x20000000) v.s.b = k | 0x400;']])
