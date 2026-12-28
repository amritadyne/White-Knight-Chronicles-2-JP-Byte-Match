import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n559; from n555 import *
MV={}
for nm,x in (('A',(0,0,4,'w12')),('B',(0,0,5,'w12')),('C',(0,2,4,'1w2')),('D',(0,3,4,'1w2')),('0',(0,0,4,'1w2'))): MV[nm]=n559.gen(x[0],x[1],x[2],x[3],0,'').replace('0103235c',a)
MCX['9']=MC['0']; MCX['a']='static inline u16 mcw(char c, u16*, const Cv_%s& v) { u16 w = 0; Mb s; m2w_%s(&w, &c, 1, &s, v.a); return w; }'%(a,a)
MCX['b']='static inline u16 mcw(char c, u16*, const Cv_%s& v) { u16 w; Mb s; w = 0; m2w_%s(&w, &c, 1, &s, v.a); return w; }'%(a,a)
MCX['c']='static inline u16 mcw(char c, u16*, const Cv_%s& v) { Mb s; u16 w; m2w_%s((w = 0, &w), &c, 1, &s, v.a); return w; }'%(a,a)
MC.update(MCX)
J=[]
for (kn,k),bn,mn in itertools.product(MV.items(),BO,MCX):
  INI['0']=GR+BO[bn]; J.append((src(mn,'0','mcv()').replace(mk,k),'_'.join((kn,bn,mn))))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:16]); open(S+'/np1.cpp','w').write(J[r[0][2]][0])
  from n556 import show; show(J)
