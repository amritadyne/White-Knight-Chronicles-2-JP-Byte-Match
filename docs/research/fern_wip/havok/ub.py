"""ub.py: takes nb_/clt_/dnb_/nsw_/vwt_ADDR.cpp improvements into best/ and best.txt (scores by kp.run)"""
import os,sys,re,glob,io,contextlib; S=os.environ['S']; sys.path.insert(0,S); from kp import run
done=set(open(S+'/m_new.txt').read().split()); B={}
for l in open(S+'/best.txt'):
  f=l.split()
  if len(f)>3: B[f[0]]=l
for f in glob.glob(S+'/nb_*.cpp')+glob.glob(S+'/clt_*.cpp')+glob.glob(S+'/dnb_0*.cpp')+glob.glob(S+'/vwt_0*.cpp')+glob.glob(S+'/crf_0*.cpp')+glob.glob(S+'/arn_0*.cpp')+glob.glob(S+'/pct_0*.cpp')+glob.glob(S+'/oca_0*.cpp'):
  a=os.path.basename(f)[-12:-4]
  if a in done or a not in B or not os.path.exists(S+'/best/%s.cpp'%a): continue
  fl=B[a].split()[3:]; t=open(f).read(); o=open(S+'/best/%s.cpp'%a).read(); m=re.search(r'// as \.(\S+)',t)
  if not m or t==o: continue
  with contextlib.redirect_stdout(io.StringIO()):
    try: r=run(a,m.group(1),[(o,'o'),(t,'n')],fl)
    except Exception: continue
  d={x[1]:x[0] for x in r}
  if d.get('n',9999)<d.get('o',9999):
    print(a,d['o'],'->',d['n']); open(S+'/best/%s.cpp'%a,'w').write(t); B[a]='%s %d x.cpp %s\n'%(a,d['n'],' '.join(fl))
L=[l for l in open(S+'/best.txt') if len(l.split())<=3]
open(S+'/best.txt','w').writelines(L+list(B.values()))
