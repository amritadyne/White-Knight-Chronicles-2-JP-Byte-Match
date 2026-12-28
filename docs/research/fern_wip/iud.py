from iu2 import *; import random,time
s=open(S+'/hp/iuc.cpp').read(); init('00e7ca30',s); random.seed(3)
hd=s[s.index('  Ck* src = '):s.index('  for (;;)')]
w0='dst = sp; sp = 0; wr++; beg = out = dst->bg();'; assert w0 in s
WR=[w0]
for p in itertools.permutations(['sp = 0;','wr++;','out = dst->bg(); beg = out;']): WR.append('dst = sp; '+' '.join(p))
for p in itertools.permutations(['sp = 0;','wr++;','beg = dst->bg(); out = beg;']): WR.append('dst = sp; '+' '.join(p))
WR+=['dst = sp; beg = dst->bg(); sp = 0; wr++; out = beg;','dst = sp; out = dst->bg(); sp = 0; wr++; beg = out;','dst = sp; out = dst->bg(); wr++; beg = out; sp = 0;','dst = sp; wr++; sp = 0; out = beg = dst->bg();']
# declaration order through forward declarations
nm=['Ck* dst;','char* beg;','char* out;','int rd;','int wr;','Ck* sp;','char* in;','char* end;','Ck* src;']
As=['src = ch[0]; end = src->en(); dst = nk(); in = src->bg(); rd = 1; wr = 0; sp = 0; out = dst->bg(); beg = out;','src = ch[0]; end = src->en(); dst = nk(); in = src->bg(); out = dst->bg(); rd = 1; wr = 0; sp = 0; beg = out;','src = ch[0]; end = src->en(); dst = nk(); rd = 1; wr = 0; sp = 0; in = src->bg(); beg = dst->bg(); out = beg;']
n4=re.search(r'const int l = src->m_0;',s)
J=[]
def mk1():
  q=nm[:]; random.shuffle(q)
  return s.replace(hd,'  '+' '.join(q)+' '+random.choice(As)+'\n').replace(w0,random.choice(WR))
def f(x):
  O=comp('fn_00e7ca30',x,gmk.FL); return (cnt(gmk.TG,O),cnt(gmk.NT,nz(O)))
E=time.time()+105; best=(999,); n=0
with ThreadPoolExecutor(4) as p:
  J=[s.replace(w0,w) for w in WR]+[s.replace(hd,'  '+' '.join(nm)+' '+a+'\n').replace(w0,w) for a in As for w in WR]
  while time.time()<E and best[0]:
    for x,r in zip(J,p.map(f,J)):
      n+=1
      if r<best: best=r; open(S+'/hp/iud.cpp','w').write(x); print(n,r,flush=True)
    J=[mk1() for _ in range(48)]
r=open(S+'/hp/iud.cpp').read(); show(r,w=170); raw(r,n=0,m=24)
