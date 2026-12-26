import ny2; from ny2 import *
src04=F['00ae04ec'][0][1]; F0=dict(F); f1=F['00ae1ab4'][26][1]; f22=[F['00ae022c'][0][1],F['00ae022c'][2][1],F['00ae022c'][1][1]]
F.clear()
VL='extern "C" { static __attribute__((noinline)) void fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } }\n'
def st_(s): return s.replace('void fn_00adea8c(const char*, ...); ','').replace('struct T {',VL+'struct T {',1)
F['00ae04ec']=[('',st_(src04))]
F['00ae022c']=[('',st_(s).replace('u32 fl; char nm[8];',p)) for s in f22 for p in ('u32 fl; u32 pd; char nm[8];','u32 fl, pd; char nm[8];','int fl; int pd; char nm[8];')]
F['00ae1ab4']=[('',f1.replace('struct U { u8 x[4]; };',u)) for u in ('struct U { u32 x; };','struct U { u16 a, b; };','struct U { u16 a; u8 b, c; };','struct U { int x; ~U() {} };','struct U { u8 x; u8 y; u16 z; };','struct U { float x; };','struct U { u32 x; U() {} U(const U& o) : x(o.x) {} };')]
for ch in ('bool a = t->ch == 3 || (int)t->ch == 1;','u32 ch = t->ch; bool a = ch == 3 || ch == 1;','bool a = ver(t);','bool a = (t->ch == 3) | (t->ch == 1);','int ch = t->ch; bool a = true; if (ch != 3) a = ch == 1;','bool a = t->ch == 3 ? true : t->ch == 1;'):
 for bb in ('bool b = t->a20 != 0 && t->a20 < t->a24 * t->a28;','bool b = t->a20 && !(t->a20 >= t->a24 * t->a28);','bool b = szk(t);'):
  for m in ('bool m = t->fmt == 0x50534152;','u32 m = t->fmt;'):
   for ret in ('bool c = t->a24 >= 30; bool d = t->a32 <= 255; return M && a && b && c && d;','bool c = t->a24 > 29; bool d = t->a32 < 256; int r = 0; if (M && a && b && c && d) r = 1; return r;','u32 c = t->a24, d = t->a32; return M && a && b && c > 29 && d <= 255;'):
    C('00ae19a0','P1T',z+T9+'static inline bool ver(T* t) { return t->ch == 3 || t->ch == 1; }\nstatic inline bool szk(T* t) { return t->a20 != 0 && t->a20 < t->a24 * t->a28; }\nint f(T* t) { %s %s %s %s }'%(m,ch,bb,ret.replace('M','m' if 'bool m' in m else 'm == 0x50534152')))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],26); print([(x[0],x[2][-7:-4]) for x in r][:5])
