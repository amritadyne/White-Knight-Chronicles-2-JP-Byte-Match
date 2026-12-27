import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
AR='struct Fl { int f; };\ntemplate <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };\n'
a='00e05118'; O=[]
for wo in ['struct WO { static void* operator new(__SIZE_TYPE__, void* q) { return q; } virtual ~WO(); int z[33]; WO(Fl) __asm__("fn_00e1fdfc"); };\n']:
  for ex in [0,1]:
    for f in ['void f(void* p, Fl f) { new (p) Sm(f); }\n// as ._Z1fPv2Fl %s\n','void f(void* p, int i) { Fl f; f.f = i; new (p) Sm(f); }\n// as ._Z1fPvi %s\n','void* f(void* p, Fl f) { return new (p) Sm(f); }\n// as ._Z1fPv2Fl %s\n']:
      for wh in [0,1]:
        ab='Ar<int> a, b;'
        s=AR+wo+'struct Ph : WO { %s Ph(Fl f) : WO(f) {} virtual ~Ph(); };\nstruct SP : Ph { %s int y[44]; SP(Fl f) : Ph(f) {} virtual ~SP(); };\n'%((ab,'') if wh else ('',ab))
        s+='struct Sm : SP { Ar<int> c; Sm(Fl f) : SP(f) {} virtual ~Sm(); };\n'+f%a
        O.append(s)
go(a,O,1300)
