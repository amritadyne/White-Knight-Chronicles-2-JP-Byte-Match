import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from n771 import *; import mkpad
DF=''.join(l+'\n' for l in ''.join(open(S+'/qout_landed/sg_01037248.cpp').readlines()).split('\n') if l.startswith('#define P'))
def pad(t,n):
  t=t.replace('int Ng_0103d110::getifld',DF+'static inline __attribute__((always_inline)) void pad_(u32 x) { '+mkpad.stm(n)+' }\nint Ng_0103d110::getifld',1)
  return t.replace('  char* p = a;','  pad_(fl);\n  char* p = a;',1)
if __name__=='__main__':
  J=[]
  for on in sys.argv[1]:
    for n in range(*map(int,sys.argv[2:5])): J.append((pad(mk4(OQ[on],f0(int(sys.argv[5]),0)),n),on+str(n)))
  r=shape(A,SY,J,["-O2"]); print([x[:2] for x in r][:14]); print(sorted((x[1],x[0]) for x in r)[::max(1,len(r)//30)]); open(S+'/ng_%s.cpp'%A,'w').write(J[r[0][2]][0])
