import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/004f074c.cpp').read(); print(ns(s))
vc=re.search(r'struct VC \{.*?\} \};|struct VC \{.*\};\n',s); 
i=s.index('struct VC {'); j=s.index('\n',i); print(s[i:j]); k=s.index('extern "C" int fn_004f074c'); print(s[k:])
defs={'a':'struct VC { vector float v; float& operator[](int i) { return *((float*)&v + i); } };',
'b':'struct F3 { float x, y, z; float& operator[](int i) { return (&x)[i]; } }; struct VC { union { vector float v; float f[4]; }; float& operator[](int i) { return f[i]; } };',
'c':'struct VC { vector float v; float& operator[](u32 i) { return reinterpret_cast<float*>(this)[i]; } VC() {} };',
'd':'struct VC { vector float v; VC() {} VC(const VC& o) { v = o.v; } float& operator[](int i) { return ((float*)this)[i]; } };',
'e':'struct VC { vector float v; void s0(float a) { *(float*)this = a; } float& operator[](int i) { float* p = (float*)this; return p[i]; } };',
'g':'struct VC { vector float v; float& operator[](int i) { return ((float*)(u32)this)[i]; } };',
'h':'struct VC { vector float v; float& operator[](int i) { return *(float*)((u32)this + i * 4); } };',
'k':'struct VC { vector float v; float* f() { return (float*)&v; } float& operator[](int i) { return f()[i]; } ~VC() {} };'}
bod={'0':None,'1':'int r = 0; Sv* p = a + 1; float t; if (n == 7) { t = fn_0003fa18(a); float d = g_014a54b8->f0; VC u; u[0] = fn_0003fa18(p++); u[1] = fn_0003fa18(p++); u[2] = fn_0003fa18(p++); VC w; w[0] = fn_0003fa18(p++); w[1] = fn_0003fa18(p++); w[2] = fn_0003fa18(p++); M* m = g_014fd470->k8; m->go(u); fn_00512e68(m, w.v, t / d); r = 1; } return r; }',
'2':'if (n != 7) return 0; Sv* p = a + 1; float t = fn_0003fa18(a); float d = g_014a54b8->f0; VC u; u[0] = fn_0003fa18(p++); u[1] = fn_0003fa18(p++); u[2] = fn_0003fa18(p++); VC w; w[0] = fn_0003fa18(p++); w[1] = fn_0003fa18(p++); w[2] = fn_0003fa18(p++); M* m = g_014fd470->k8; m->go(u); fn_00512e68(m, w.v, t / d); return 1; }',
'3':'Sv* p = a + 1; switch (n) { case 7: { float t = fn_0003fa18(a); float d = g_014a54b8->f0; VC u; u[0] = fn_0003fa18(p++); u[1] = fn_0003fa18(p++); u[2] = fn_0003fa18(p++); VC w; w[0] = fn_0003fa18(p++); w[1] = fn_0003fa18(p++); w[2] = fn_0003fa18(p++); M* m = g_014fd470->k8; m->go(u); fn_00512e68(m, w.v, t / d); return 1; } } return 0; }'}
sg='extern "C" int fn_004f074c(Sv* a, int n) { '
R=[]
for d,x in defs.items():
  for b,y in bod.items():
    t=s[:i]+x+s[j:k]+(s[k:] if y is None else sg+y+'\n')
    # drop r-helpers
    t=re.sub(r'static inline float rf.*?return v; \}','',t,flags=re.S)
    if y is None and ('rf(' in s[k:] or 'r1(' in s[k:]): continue
    R.append((ns(t),d+b,t))
R.sort(); print([(a,b) for a,b,c in R][:12]); open('build/heron/uk/004f074c.cpp','w').write(R[0][2])
