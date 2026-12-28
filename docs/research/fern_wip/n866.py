import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n863 import *
OP={'J0':J0,'WMT':J0+'#define XS_WMT\n','F2':J0.replace('XS_FILLG 1','XS_FILLG 2'),'AI':J0+'#define XS_AI __attribute__((always_inline))\n','AIE':J0+'#define XS_AIE __attribute__((always_inline))\n','AIG':J0+'#define XS_AIG __attribute__((always_inline))\n','T':J0.replace('#define XS_DTJ\n',''),'TW':J0.replace('#define XS_DTJ\n','')+'#define XS_WMT\n','K':J0.replace('XS_DTJ','XS_DTK'),'D':J0.replace('XS_DTJ','XS_DTD'),'nomy':J0+'#undef XS_MY2\n','nomyW':J0+'#undef XS_MY2\n#define XS_WMT\n'}
if __name__=='__main__':
  J=[(fp(OP[e],0,V[p]),p+e) for e in OP for p in ('0','psg')]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
