"padt.py ADDR FLAGS LO HI STEP: sweeps the number of dead statements in build/try/sg_ADDR.cpp's pad_ and writes the middle exact one back"
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from kp import run; import mkpad
a=sys.argv[1]; fl=sys.argv[2].split(); lo,hi,st=map(int,sys.argv[3:6]); f='build/try/sg_%s.cpp'%a; t=open(f).read()
y=re.search(r'// as \.(\S+)',t).group(1); m=re.search(r'void pad_\(u32 x\) \{ ([^}]*)\}',t)
J=[(t[:m.start(1)]+mkpad.stm(n)+' '+t[m.end(1):],str(n)) for n in range(lo,hi,st)]
r=run(a,y,J,fl); z=sorted(int(x[1]) for x in r if x[0]==0); print(r[:3],z)
if z: n=z[len(z)//2]; open(f,'w').write(t[:m.start(1)]+mkpad.stm(n)+' '+t[m.end(1):]); print('pad',n)
