# uni.py: sweep drafts: struct of floats / arrays -> anonymous union (member access gets alias set 0)
import sys,re,os,glob,time
exec(open('/tmp/claude-0/h1516.py').read().split("def srch")[0])
from concurrent.futures import ThreadPoolExecutor
mt=set(x.strip().lower().replace('0x','').zfill(8) for x in open('/tmp/claude-0/s/mt'))
ads=sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob('build/heron/uk/*.cpp'))
rx=re.compile(r'struct (\w+)(?: : \w+)? \{([^{}]*)\}')
def vs(s):
  out=[]; 
  for m in re.finditer(r'(struct \w+ \{ *)((?:(?:float|s16|u16|s32|u32|int|short|vf4) [\w, \[\]]+; *)+)',s):
    b=m.group(2).strip(); tys=set(re.findall(r'(?:^|; *)(\w+) ',b))
    if len(tys)!=1 or len(b)>70: continue
    ty=tys.pop()
    if '[' in b: n='union { %s int zu_; };'%b
    else: n='union { struct { %s }; %s zv_[%d]; };'%(b,ty,b.count(',')+b.count(';'))
    out.append(s[:m.start(2)]+n+' '+s[m.end(2):])
  for m in re.finditer(r'\bfloat (\w+\[4\]);',s): out.append(s[:m.start()]+'union { float %s; int zu_%d; };'%(m[1],m.start())+s[m.end():])
  return out[:14]
def one(ad):
  fn='build/heron/uk/%s.cpp'%ad
  try:
    s=open(fn).read(); V=vs(s)
    if not V: return
    b0=best=sc(s); 
    if b0==0 or b0>=999: return
    for r in range(2):
      ch=False
      for v in (V if r==0 else vs(s)):
        x=sc(v)
        if x<best: best=x; s=v; ch=True
      if not ch: break
    if best<b0:
      open(fn,'w').write(s); print(ad,b0,best,flush=True)
  except Exception as e: print(ad,'err',repr(e)[:80],flush=True)
with ThreadPoolExecutor(int(os.environ.get('W','2'))) as ex: list(ex.map(one,[a for a in ads if a.zfill(8) not in mt]))
print('done')
