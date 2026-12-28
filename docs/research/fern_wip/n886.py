import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n885 import *
YK=YP.replace('IostPcjjjj','IostPKcjjjj')
def cc(s): return s.replace('E c, char* p,','E c, const char* p,').replace('p = (char*)gs.cstr()','p = gs.cstr()').replace(YP,YK)
if __name__=='__main__':
  J=[(cc(hsrc(h,lambda t:(ZN if z else nos)(DP[dp](V[sg](t))),n)),'%s/%d/%s/%s/%d'%(h,z,dp,sg,n)) for h in (A1,'my1','0') for z in (0,1) for dp in DP for sg in ('psg','0') for n in (1,31)]
  r=run(AP,YK,J,['-O2']); print([x[:2] for x in r][:30]); open(S+'/w_ns.cpp','w').write(J[r[0][2]][0])
