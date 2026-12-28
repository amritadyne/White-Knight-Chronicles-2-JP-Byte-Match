"""crfa.py SECS I/N [MAXRAW] [PERFN]: crf.py over best.txt"""
import sys,os,time; from crf import *; import gmk; from ppfix import fix
E=time.time()+int(sys.argv[1]); I,N=map(int,sys.argv[2].split('/')); mx=int(sys.argv[3]); pf=float(sys.argv[4])
rd=lambda p:set(l.split()[0] for l in open(p) if l.strip()) if os.path.exists(p) else set()
D=rd(S+'/crf.done')|rd(S+'/qsyms.txt')|rd(S+'/m_now.txt')
L=[l.split() for l in open(S+'/best.txt') if len(l.split())>3]; L=sorted((x for x in L if x[0] not in D and int(x[1])<=mx and int(x[0],16)%997%N==I),key=lambda x:int(x[1]))
print(len(L),'to do')
for x in L:
  if time.time()>E: break
  a=x[0]; open(S+'/crf.done','a').write(a+'\n'); f=[p for p in (S+'/best/%s.cpp'%a,S+'/'+x[2]) if os.path.exists(p)]
  if not f: continue
  try:
    b=fix(open(f[0]).read()); gmk.FL[:]=x[3:]; init(a,b); T=gmk.TG; X=sites(b); O=O_(b); r0=cnt(T,O); F=time.time()+pf
    J=[[q] for q in X]+[list(c) for c in itertools.combinations(X,2)]; bst=(r0,None)
    for P in J:
      if time.time()>F or bst[0]==0: break
      try: O=O_(app(b,P)); v=cnt(T,O) if O else 9999
      except Exception: v=9999
      if v<bst[0]: bst=(v,P)
    if bst[1]: 
      s='%s %d -> %d %s'%(a,r0,bst[0],[p[3] for p in bst[1]]); print(s,flush=True); open(S+'/crf_%s.cpp'%a,'w').write(app(b,bst[1])); open(S+'/crf.log','a').write(s+'\n')
  except Exception as e: pass
