# rz.py LO HI: best score of every near-miss file again with the current bat (zeros only)
import os,sys,re,glob,bat
S=os.environ['S']; lo,hi=int(sys.argv[1],16),int(sys.argv[2],16)
have=set(open(S+'/m_now.txt').read().split())|{g[-12:-4] for g in glob.glob(S+'/gm/*.cpp')}|{g[-12:-4] for g in glob.glob(S+'/held/*.cpp')}
fs={}
for f in glob.glob(S+'/best/*.cpp')+glob.glob(S+'/tym/p*_*.cpp')+glob.glob(S+'/keep/*.cpp'):
    a=f[-12:-4]
    if re.fullmatch('[0-9a-f]{8}',a) and lo<=int(a,16)<hi and a not in have and 'r2' in open(f).read()[:0]+'r2' : fs.setdefault(a,[]).append(f)
for a in sorted(fs):
    if not any(re.match(r'addi r\d+,r2',x) for x in bat.target(a)): continue
    for fl in (['-O2'],['-O3'],['-O3','-fno-strict-aliasing','-fno-exceptions']):
        r,_=bat.score(a,[open(f).read() for f in fs[a]][:40],fl=fl); print(a,fl[0],min(r),fs[a][r.index(min(r))][-20:],flush=True)
print('done')
