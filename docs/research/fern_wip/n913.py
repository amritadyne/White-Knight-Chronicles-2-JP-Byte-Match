import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n912 import *
LI=rp(('struct Lo { Fb* p;','struct Lm : Fb { char pad[64]; };\nstruct Lo { Lm* p;'))
if __name__=='__main__':
  J=[(base(LI,uf(T[a]),S3[b]),a+'/'+b) for a in T for b in ('s0','cn','z') if a[2]!='d']
  J+=[(base(LI,RR[a],NN[b]),a+'N'+b) for a in ('0','mp') for b in NN]
  J+=[(base(CT[b],LI,RR[a]),a+'C'+b) for a in ('0','mp') for b in CT]
  J+=[(base(TH[b],LI,RR[a]),a+'T'+b) for a in ('0','mp') for b in TH]
  grp(ev(J,top=2))
