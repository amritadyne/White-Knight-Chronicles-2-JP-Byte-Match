import bat,os,sys,glob,re
S=os.environ['S']; have={re.search(r'([0-9a-f]{8})\.cpp',p)[1] for p in glob.glob(S+'/gm/*.cpp')+glob.glob(S+'/rtok/0*.cpp') if re.search(r'([0-9a-f]{8})\.cpp',p)}|set(open(S+'/m_land14.txt').read().split())
lo,hi=sys.argv[1:3]
A=sorted({re.search(r'([0-9a-f]{8})\.cpp',p)[1] for p in glob.glob(S+'/keep/hj_*.cpp') if re.search(r'([0-9a-f]{8})\.cpp',p)})
for a in A:
    if a in have or not lo<=a<hi: continue
    best=None
    for p in ('/rtok/near_%s.cpp','/keep/hj_%s.cpp','/keep/hz_%s.cpp'):
        if os.path.exists(S+p%a):
            try: r,D=bat.score(a,[open(S+p%a).read()],fl=['-O2'])
            except Exception: continue
            if best is None or r[0]<best[0]: best=(r[0],D[0] if r[0]<999 else None,p%a)
    if best and best[0]<=8 and best[0]>0: print('##',a,best[0],best[2]); bat.show(a,best[1],420)
