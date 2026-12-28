# qh.py ADDR FILE SYM CLASS..: rename classes with address suffix, try, queue as hkt_x
import sys,re,os,subprocess; S=os.environ['S']; a,f,s=sys.argv[1:4]; t=open(f).read()
for k in sys.argv[4:]:
  t=re.sub(r'\b%s\b'%k,k+'_'+a,t); n=k+'_'+a; s=re.sub(r'(?<!\d)%d%s(?![a-z0-9_])|(?<=[A-Z])%d%s(?=[A-Z0-9a-z])|(?<!\d)%d%s'%((len(k),k)*3),'%d%s'%(len(n),n),s)
t+='// as .%s %s\n'%(s,a); p='build/try/hkt_x_%s.cpp'%a; open(p,'w').write(t)
r=subprocess.run(['python3','tools/try.py',p,'-O3','-fno-strict-aliasing','-fno-exceptions'],capture_output=True,text=True).stdout; print(r[:300])
if 'MATCH' in r:
  open(S+'/qout/hkt_x_%s.cpp'%a,'w').write(t); q=open(S+'/qsyms.txt').read()
  l='%s src/game/hkt_x_%s.cpp:.%s\n'%(a,a,s)
  if l not in q: open(S+'/qsyms.txt','a').write(l)
