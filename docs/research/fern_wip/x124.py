import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
a='00e05118'; O=[]
AS=['struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };','struct Ar { T* d; int n; int c; Ar() { d = 0; n = 0; c = 0x80000000; } };','struct Ab { T* d; int n; int c; Ab() : d(0), n(0), c(0x80000000) {} };\ntemplate <class T> struct Ar : Ab<T> { };','struct Ab { T* d; int n; int c; Ab() : d(0), n(0), c(0x80000000) {} };\ntemplate <class T> struct Ar : Ab<T> { Ar() {} };','struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} Ar(Fl) : d(0), n(0), c(0x80000000) {} };','struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} Ar(int k) : d(0), n(0), c(k) {} };']
for ar in AS:
 for dt in ['virtual ~%s();','virtual ~%s() {}']:
  for ab,ini,ci in [('Ar<int> a, b;','',''),('struct Ls { Ar<int> a, b; } l;','',''),('Ar<int> a, b;',', a(), b()',', c()'),('Ar<int> a, b;',', a(f), b(f)',', c(f)'),('Ar<int> a, b;','',', c(f)')]:
   if '(f)' in ini+ci and 'Ar(Fl)' not in ar: continue
   for wh in [0,1]:
    for x in ['','struct Mt { V4 q[11]; };']:
     for fn in ['void f(void* p, Fl f) { new (p) Sm(f); }\n// as ._Z1fPv2Fl %s\n','Sm* f(Sm* p, Fl f) { new (p) Sm(f); return p; }\n// as ._Z1fP2Sm2Fl %s\n','void f(void* p, int i) { Fl f = {i}; new (p) Sm(f); }\n// as ._Z1fPvi %s\n']:
      s='typedef vector float V4;\nstruct Fl { int f; };\ntemplate <class T> '+ar+'\n'+x+'\nstruct WO { static void* operator new(__SIZE_TYPE__, void* q) { return q; } virtual ~WO(); int z[33]; WO(Fl) __asm__("fn_00e1fdfc"); };\n'
      s+='struct Ph : WO { %s Ph(Fl f) : WO(f)%s {} %s };\nstruct SP : Ph { %s %s SP(Fl f) : Ph(f)%s {} %s };\n'%(ab if wh else '',ini if wh else '',dt%'Ph','' if wh else ab,'Mt y;' if x else 'int y[44];','' if wh else ini,dt%'SP')
      s+='struct Sm : SP { Ar<int> c; Sm(Fl f) : SP(f)%s {} %s };\n'%(ci,dt%'Sm')+fn%a
      O.append(s)
r=[];D=[]
for i in range(0,len(O),40): x,d=bat.score(a,O[i:i+40]); r+=x; D+=d
k=min(range(len(r)),key=lambda i:r[i]); print(sorted(set(r)),k); open(S+'/keep/hj_%s.cpp'%a,'w').write(O[k])
if r[k]: bat.show(a,D[k],900)
else:
    for b in (a,'00e01540'): print(kp.keep(b,O[k].replace(a,b)))
