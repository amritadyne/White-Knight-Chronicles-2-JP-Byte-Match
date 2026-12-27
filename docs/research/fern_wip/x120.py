import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
AR='template <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} %s };\n'
O=[]
for wo in ['struct WO { virtual ~WO(); int z[Z]; WO(int) __asm__("fn_00e1fdfc"); };','struct R0 { virtual ~R0(); int z0; R0() {} }; struct WO : R0 { virtual ~WO(); int z[Z1]; WO(int) __asm__("fn_00e1fdfc"); };','struct R0 { virtual ~R0(); int z0; }; struct WO { virtual ~WO(); int z[Z]; WO(int) __asm__("fn_00e1fdfc"); };']:
  for lv in ['struct L : WO { L(int f) : WO(f) {} };','struct L : WO { L(int f) : WO(f) {} virtual ~L() {} };','typedef WO L;']:
    for ad in ['','~Ar() {}','~Ar(); ']:
      for ab in ['Ar<int> a, b;','struct Q : Ar<int> { }; Q a, b;','struct Q : Ar<int> { Q() {} }; Q a, b;']:
        for d1 in ['virtual ~SP();','virtual ~SP() {}']:
          O.append(wo.replace('Z1','32').replace('Z','33')+'\n'+AR%ad+lv+'\nstruct SP : L { '+ab+' SP(int f) : L(f) {} '+d1+' };\nstruct Sm : SP { char y[176]; Ar<int> c; Sm(int f); virtual ~Sm(); };\nSm::Sm(int f) : SP(f) {}\n// as ._ZN2SmC1Ei 00e05118\n')
go('00e05118',O)
