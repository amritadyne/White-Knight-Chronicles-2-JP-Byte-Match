import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='01033f74'; sy='_Z11fn_01033f74PPK11Fb_01033f74'
b=open(S+'/qout/sg_01031c64.cpp').read().replace('01031c64',a)
A=lambda s:s.replace('_A','_'+a)
b=re.sub(r'// as[^\n]*\n?','',b)
li=re.search(r'struct Li_01033f74 \{.*?\};\n',b).group(0)
nl=A('struct Li_A { char q[144]; Li_A(const char* s) __asm__("fn_00bb247c"); ~Li_A() __asm__("fn_00bb0f00"); Cv_A gc() const { return Cv_A(); } const Lc_A* gl() const { return fn_00b90cf0(); } };\n')
b=b.replace(li,nl)
FB=A('''struct Fb_A { u32 m_4; Fb_A(u32 r) : m_4(r) {} virtual ~Fb_A() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
struct B0_A : Fb_A { B0_A(u32 r) : Fb_A(r) {} virtual ~B0_A() {} };
''')
m=re.search(r'struct Mp_01033f74 \{ void\* v; u32 r; ',b); assert m
i=b.index('void Mp_01033f74::init('); body=b[i:]; body=body[body.index('{'):].strip()
J=[]
for dr,ct,ds,rv in itertools.product(('Fb_A','B0_A'),('Mp_A(u32 r = 0, bool i = false) : @B(r), in(i) { Li_A l("C"); init(l); }','Mp_A(u32 r = 0, bool i = false) : @B(r) { in = i; Li_A l("C"); init(l); }'),('virtual ~Mp_A() { tidy(); }','virtual ~Mp_A();'),(3,)):
  t=b[:i].replace(m.group(0),FB+A('struct Mp_A : @B { ').replace('@B',A(dr)))
  t=t.replace(A('void init(const Li_A& l); };'),A(ct.replace('@B',dr)+' '+ds)+A(' void init(const Li_A& l) ')+body+' };')
  t+=A('unsigned long fn_A(const Fb_A** p) { if (p != 0 && *p == 0) *p = new Mp_A; return 3; }\n// as .%s '%sy)+a+'\n'
  J.append((t,dr[0]+str(ct.count('in = i'))+str(ds.count('tidy'))))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/mpc.cpp','w').write(J[r[0][2]][0])
