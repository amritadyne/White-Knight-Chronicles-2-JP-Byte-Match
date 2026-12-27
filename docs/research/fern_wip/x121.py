import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
AR='struct Fl { int f; };\ntemplate <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };\n'
for a in ['00e05118','00e01540']:
  O=[]
  for wo in ['struct WO { virtual ~WO(); int z[33]; WO(Fl) __asm__("fn_00e1fdfc"); };','struct R0 { virtual ~R0(); int z0; R0() {} }; struct WO : R0 { virtual ~WO(); int z[32]; WO(Fl) __asm__("fn_00e1fdfc"); };']:
    for d0 in ['virtual ~Ph();','virtual ~Ph() {}','']:
      for d1 in ['virtual ~SP();','virtual ~SP() {}']:
        for y in ['int y[44];','V4 m[11];']:
          O.append(('typedef vector float V4;\n' if 'V4' in y else '')+AR+wo+'\nstruct Ph : WO { Ar<int> a, b; Ph(Fl f) : WO(f) {} '+d0+' };\nstruct SP : Ph { '+y+' SP(Fl f) : Ph(f) {} '+d1+' };\nstruct Sm : SP { Ar<int> c; Sm(Fl f); virtual ~Sm(); };\nSm::Sm(Fl f) : SP(f) {}\n// as ._ZN2SmC1E2Fl %s\n'%a)
  go(a,O)
