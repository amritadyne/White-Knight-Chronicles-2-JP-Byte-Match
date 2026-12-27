import os,glob,re,sys
S=os.environ['S']; G=lambda p:re.search(r'([0-9a-f]{8})\.cpp',p)
have={G(p)[1] for p in glob.glob(S+'/gm/*.cpp')+glob.glob(S+'/rtok/0*.cpp') if G(p)}|set(open(S+'/m_land14.txt').read().split())|set(open(S+'/m_now.txt').read().split())
d={}
for p in ['/keep/hj_','/keep/hz_','/rtok/near_']:
    for f in glob.glob(S+p+'0*.cpp'): d.setdefault(G(f)[1],[]).append(f)
for a in sorted(d):
    if a not in have and sys.argv[1]<=a<sys.argv[2]: print(d[a][-1])
