import sys,os,struct,re,pickle; sys.path.insert(0,os.environ['S'])
import vl as V, vmath
from vl import *
M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base7.log').read()))
A=[];s=0
for a,n in F.items():
    if a in M or n>4000: continue
    W=struct.unpack('>%dI'%(n//4),o.read(a,n)[:n//4*4])
    st=sum(w>>26==31 and w&0x7fe==0x1ce for w in W)
    if st>=4 and not any(w>>26==4 and w&0x7ff!=1220 for w in W): A.append(a)
print(len(A),sum(F[a] for a in A))
import signal
R=[];nl=0
for a in A:
    signal.signal(signal.SIGALRM,lambda *x:(_ for _ in ()).throw(TimeoutError())); signal.alarm(5)
    try: r=L.lift(a,struct.unpack('>%dI'%(F[a]//4),o.read(a,F[a])),AR)
    except BaseException as e: r=None
    signal.alarm(0)
    if not r: nl+=1; continue
    try: c=vmath.copies(r[1])
    except Exception as e: print('%08x'%a,repr(e)); continue
    if c!=r[1]: R.append((a,c.count('vm_mat4')//2))
print('unlifted',nl,'copies',len(R),' '.join('%08x/%d:%d'%(a,F[a],k) for a,k in sorted(R,key=lambda z:F[z[0]])[:60]))
pickle.dump([a for a,k in R],open(os.environ['S']+'/cp.pkl','wb'))
