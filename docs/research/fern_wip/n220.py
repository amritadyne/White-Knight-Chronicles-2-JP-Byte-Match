import os,sys; S=os.environ['S']; W0=sys.argv[1:]; sys.argv=['x','none']
s=open(S+'/n219.py').read(); s=s.replace("go3('00bb71ec'","0 and go3('00bb71ec'"); exec(s)
v=V[13].replace('const char* r ','char* r ')
go3('00bb71ec','_ZN11Lf_X3addEPS_iPKc',[v])
F='struct Lf_X { u32 z[29]; Ss n; Lf_X(int c, const char* q) __asm__("fn_00bb7f28"); ~Lf_X() __asm__("fn_00bb0f00"); Ss name() const { return n; } }; extern "C" void fn_00bb75f4(Lf_X&, int, Li_X*, const Lc_X*);\n'
V=[]
TH=['throw std::runtime_error("bad locale name");','{ std::runtime_error e("bad locale name"); throw e; }','{ throw std::runtime_error(Ss("bad locale name")); }']
for q in ('Lc_X::Lc_X(const char* q, int c) : p(new Li_X) {','Lc_X::Lc_X(const char* q, int c) { p = new Li_X;'):
   for t in TH:
    for b in (' try { Li_X::init(); Lf_X i(c, q); if (cq_X(i.name(), "*") == 0) @T fn_00bb75f4(i, c, p, 0); } catch (...) { delete p->dec(); throw; } }',' try { Li_X::init(); { Lf_X i(c, q); if (cq_X(i.name(), "*") == 0) @T fn_00bb75f4(i, c, p, 0); } } catch (...) { delete p->dec(); throw; } }'):
     V.append(CM+F+q+b.replace('@T',t))
go3('00bb8614','_ZN11Lc_XC1EPKci',V,sub=[('Lc_X(const Lc_X& o);','Lc_X(const char* q, int c);')])
