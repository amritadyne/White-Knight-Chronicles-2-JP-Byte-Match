exec(open('/tmp/claude-0/mv.py').read())
exec(open('/tmp/claude-0/lay.py').read())
def VT(d):
    n=max(d)+1; return ' '.join(d.get(i,'virtual void v%d();'%i) for i in range(n))
VC='struct VC { vector float v; float& operator[](int i) { return ((float*)this)[i]; } void set(float a, float b, float c) { float* f = (float*)this; f[0] = a; f[1] = b; f[2] = c; } };\n'
SVD='struct Sv { u32 t, v; }; extern "C" { float fn_0003fa18(Sv*); int fn_0003f9e4(Sv*); }\n'
VE='#include "wkc2_ppu.h"\n'
Z='((vector float){0, 0, 0, 0})'
