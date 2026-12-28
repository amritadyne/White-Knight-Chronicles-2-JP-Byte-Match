"""mko.py [MAX]: writes open.txt: the open near misses (not matched, not queued), Havok first, closest first"""
import os,sys; S=os.environ['S']; mx=int(sys.argv[1]) if len(sys.argv)>1 else 60
done=set(open(S+'/m_new.txt').read().split())|{l.split()[0] for l in open(S+'/qsyms.txt') if l.strip()}; b={}
for l in open(S+'/best.txt'):
  f=l.split()
  if len(f)>3 and f[1].isdigit() and f[0] not in done and os.path.exists(S+'/best/%s.cpp'%f[0]): b[f[0]]=(int(f[1]),l)
o=[v[1] for a,v in sorted(b.items(),key=lambda x:(x[0]<'00c80000',x[1][0])) if v[0]<=mx]
open(S+'/open.txt','w').writelines(o); print(len(o))
