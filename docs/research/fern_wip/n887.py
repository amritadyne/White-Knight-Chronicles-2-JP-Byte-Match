import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n886 import *
PP="    p = (char*)gs.cstr();"
PV={'0':PP,'i':"    p = &gs.at(0);",'m':"    p = gs.my() + 0;",'s':"    { const Bs<char>& h_ = gs; p = &h_.cstr()[0]; }",'q':"    { const char* q_ = gs.cstr(); p = q_; }",'r':"    { const char& q_ = *gs.cstr(); p = &q_; }",'y':"    p = gs.my();",'z':"    p = &gs.my()[0];",'w':"    p = &*gs.cstr();"}
HW={'a':'a','b':'b','c':'c','f':'f','g':'g','h':'h','my3':'my3','or':'or'}
if __name__=='__main__':
  B0=lambda t:ZN(DP['i'](V['psg'](t)))
  J=[]
  for k,p in PV.items():
    for n in (31,): 
     for z in (0,1):
      J.append((cc(hsrc('my1',lambda t:R((PP,p))((ZN if z else nos)(DP['i'](V['psg'](t)))),n)),'%s/%d/%d'%(k,z,n)))
  for h in HW: J.append((cc(hsrc(c2('my1',h),B0,31)),'H'+h))
  for k,f in A.items():
    try: J.append((cc(hsrc('my1',lambda t:B0(f(t)) if k!='psg' else B0(t),31)),'A'+k))
    except Exception: pass
  r=run(AP,YK,J,['-O2']); print([x[:2] for x in r][:70]); open(S+'/w_ns2.cpp','w').write(J[r[0][2]][0])
