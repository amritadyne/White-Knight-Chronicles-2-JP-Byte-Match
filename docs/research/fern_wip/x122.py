import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
AR='struct Fl { int f; };\ntemplate <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };\n'
a='00e05118'; O=[];lab=[]
WO='struct WO { virtual ~WO(); int z[33]; WO(Fl) __asm__("fn_00e1fdfc"); };\n'
for n1,n2,n3 in itertools.product(range(3),range(3),range(3)):
  for where in ['Ph','PhPOD','SP','mi']:
    for ld in ['','virtual ~%s() {}']:
      s=AR+WO; prev='WO'
      def lev(n,p,k):
          t=''
          for i in range(n):
              nm='%s%d'%(p,i); t+='struct %s : %s { %s(Fl f) : %s(f) {} %s };\n'%(nm,k,nm,k,ld%nm if ld else ''); k=nm
          return t,k
      t,prev=lev(n1,'La',prev); s+=t
      if where=='Ph': s+='struct Ph : %s { Ar<int> a, b; Ph(Fl f) : %s(f) {} virtual ~Ph(); };\n'%(prev,prev); prev='Ph'
      if where=='PhPOD': s+='struct Ls { Ar<int> a, b; };\nstruct Ph : %s { Ls l; Ph(Fl f) : %s(f) {} virtual ~Ph(); };\n'%(prev,prev); prev='Ph'
      if where=='mi': s+='struct Ls { Ar<int> a, b; Ls() {} };\nstruct Ph : %s, Ls { Ph(Fl f) : %s(f) {} virtual ~Ph(); };\n'%(prev,prev); prev='Ph'
      t,prev=lev(n2,'Lb',prev); s+=t
      s+='struct SP : %s { %s int y[44]; SP(Fl f) : %s(f) {} virtual ~SP(); };\n'%(prev,'Ar<int> a, b;' if where=='SP' else '',prev); prev='SP'
      t,prev=lev(n3,'Lc',prev); s+=t
      s+='struct Sm : %s { Ar<int> c; Sm(Fl f); virtual ~Sm(); };\nSm::Sm(Fl f) : %s(f) {}\n// as ._ZN2SmC1E2Fl %s\n'%(prev,prev,a)
      O.append(s); lab.append((n1,n2,n3,where,ld))
for w in [(0,0,1,'Ph',''),(0,1,0,'Ph',''),(0,0,2,'Ph','')]:
    r_,d_=bat.score(a,[O[lab.index(w)]]); print(w,r_); bat.show(a,d_[0],1400)
r=[];D=[]
sys.exit()
z=sorted(range(len(r)),key=lambda i:r[i])[:6]; print([(r[i],lab[i]) for i in z]); bat.show(a,D[z[0]],900); open(S+'/keep/hj_%s.cpp'%a,'w').write(O[z[0]])
if r[z[0]]==0:
    for b in (a,'00e01540'): print(kp.keep(b,O[z[0]].replace(a,b)))
