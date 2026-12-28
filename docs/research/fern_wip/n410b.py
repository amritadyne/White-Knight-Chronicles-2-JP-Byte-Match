import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381b as n381; from n381b import *
def hd(x,c,endw,ini):
  t=mk(INI[0],x=x,c=c); t=t[:t.index('struct Ib'+x)]
  t=t.replace('fn_010264c0',endw)
  # full layout of the file position and the two seeks
  t=t.replace('enum Un'+x,'''struct Fz@ { u32 a, b; u16 c, d; };
struct Ps@ { int off; Fz@ fp; Mb@ st; Ps@(int o) : off(o), fp(g_01552a78@), st(g_0157f470@) {} Ps@(Mb@ s, Fz@ f) : off(0), fp(f), st(s) {} };
extern "C" { int fn_00bbec7c(void*, const Fz@*); int fn_00bbe6f0(void*, Fz@*); int fn_00b90958(void*, long, int); }
enum Un@'''.replace('@',x),1)
  t=t.replace('struct Ps'+x,'extern "C" { extern Fz@ g_01552a78; extern Mb@ g_0157f470; extern const int g_011bf480; }\nstruct Ps'.replace('@',x)+x,1).replace('g_01552a78'+x,'g_01552a78').replace('g_0157f470'+x,'g_0157f470')
  t=t.replace('bool endw() __asm__','''E* gptr() const { return *this->ign; } E* egptr() const { return *this->igc; }
  void rback() { if (gptr() == &mc) this->setg(&mc, &mc + 1, &mc + 1); }
  Ps@ seekoff(int off, int way, int); Ps@ seekpos(Ps@ p, int);
  bool endw() __asm__'''.replace('@',x))
  t+='''template <class E> Ps@ Fb@<E>::seekoff(int off, int way, int) { Fz@ fp;
  if (gptr() < egptr() && gptr() == &mc && way == 1 && cvt == 0) --off;
  if (fi == 0 || !endw() || ((off != 0 || way != 1) && fn_00b90958(fi, off, way) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps@(g_011bf480);
  rback(); return Ps@(st, fp); }
template <class E> Ps@ Fb@<E>::seekpos(Ps@ p, int) { Fz@ fp = p.fp; int off = p.off;
  if (fi == 0 || !endw() || fn_00bbec7c(fi, &fp) != 0 || (off != 0 && fn_00b90958(fi, off, 1) != 0) || fn_00bbe6f0(fi, &fp) != 0) return Ps@(g_011bf480);
  st = p.st; rback(); return Ps@(st, fp); }
'''.replace('@',x)
  return t
def full(x,c,endw):
  t=hd(x,c,endw,0)
  t=t.replace('extern template struct Fb%s<%s>;'%(x,c),'').replace('extern template struct Sb%s<%s>;'%(x,c),'')
  t+='template Fb@<%s>::~Fb@(); template Ps@ Fb@<%s>::seekoff(int, int, int); template Ps@ Fb@<%s>::seekpos(Ps@, int);\n'.replace('@',x)%(c,c,c)
  return t
if __name__=='__main__':
  for x,c,m,e,A in (('_01026c7c','char','c','fn_010264c0',('01027044','010269b4','01026c7c','01026e74')),('_0102a5f8','wchar_t','w','fn_01029e3c',('0102a9c0','0102a330','0102a5f8','0102a7f0'))):
    t=full(x,c,e); 
    if c!='char': t=t.replace(n381.PF.replace('_X',x),'')
    open(S+'/w40%s.cpp'%m,'w').write(t)
    for a,s in zip(A,('_ZN11Fb%sI%sED1Ev','_ZN11Fb%sI%sED0Ev','_ZN11Fb%sI%sE7seekposE11Ps%si','_ZN11Fb%sI%sE7seekoffEiii')):
      s=s%((x,m,x) if s.count('%')==3 else (x,m)); R=run(a,s,[(t,())],['-O2']); print(a,R[0][0],R[0][1][:700] if R[0][0]>9000 else '')
