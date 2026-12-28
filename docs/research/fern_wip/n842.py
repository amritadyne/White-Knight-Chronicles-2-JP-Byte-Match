import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n841 import *
def hl(t): return t.replace('struct Lcv { char* dp; }','struct Lcv { char p[44]; char* dp; }')
VG={'0':"e0 <= *f && *f <= e0 + 9",'r':"*f >= e0 && *f <= e0 + 9",'n':"!(*f < e0) && *f <= e0 + 9",'n2':"!(e0 > *f) && *f <= e0 + 9",'t':"({ E a_ = *f; e0 <= a_; }) && *f <= e0 + 9",'s':"({ E b_ = e0; b_ <= *f; }) && *f <= e0 + 9",'i':"le_(e0, *f) && *f <= e0 + 9",'i2':"!lt_(*f, e0) && *f <= e0 + 9",'u':"(u32)e0 <= *f && *f <= e0 + 9",'st':"({ E b_ = e0; E a_ = *f; b_ <= a_; }) && *f <= e0 + 9"}
HX=lambda t: hl(t)+'static inline bool le_(const E& a, const E& b) { return a <= b; }\nstatic inline bool lt_(const E& a, const E& b) { return a < b; }\n'
def pz(g,which):
  def f(t):
    t=q1(t); p=t.split('for (; !f.eqx(l) && '+O['DG']); assert len(p)==4,len(p)
    r=p[0]
    for i in range(1,4): r+='for (; !f.eqx(l) && '+(VG[g] if i in which else O['DG'])+p[i]
    return r
  return f
D5='  '+DS[5]+' bool bad = false;\n'
def mm(f,**k): return mk6(dict(O2,DEC=D5,**k),P0+OA,0,f,HX)
if __name__=='__main__':
  J=[(mm(pz(g,(2,3))),g) for g in VG]
  r=run(AF,YF,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AF,'w').write(J[r[0][2]][0])
