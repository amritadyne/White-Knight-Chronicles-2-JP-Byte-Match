# gdr.py FILE MINLEN FLAGS: global-alloc table (order, pseudo, name, refs, length, priority, hard reg)
import os,sys,subprocess,glob,re,math; S=os.environ['S']; R='/home/user/White-Knight-Chronicles-2-JP-Byte-Match'
G=sorted(glob.glob(R+'/tools/ppu-gcc/bin/*g++'))[0]; d=S+'/gdd'; os.makedirs(d,exist_ok=True)
for f in glob.glob(d+'/*'): os.remove(f)
open(d+'/x.cpp','w').write(open(sys.argv[1]).read())
subprocess.run([G,*(sys.argv[3:] or ['-O2']),'-I'+R+'/include','-S','x.cpp','-o','x.s','-dl','-dg','-dr'],cwd=d,capture_output=True)
t=open(glob.glob(d+'/x.cpp.*lreg')[0]).read(); g=open(glob.glob(d+'/x.cpp.*greg')[0]).read(); e=open(glob.glob(d+'/x.cpp.*expand')[0]).read()
t=t[t.rindex(';; Function'):]; g=g[g.rindex(';; Function'):]; e=e[e.rindex(';; Function'):]
P={}
for m in re.finditer(r'Register (\d+) used (\d+) times across (\d+) insns([^\n]*)',t): P[int(m.group(1))]=(int(m.group(2)),int(m.group(3)),m.group(4))
nm={}
for a,b in re.findall(r'\(reg(?:/\w)*:\w+ (\d+) \[ ([^\]]*)\]',e+t): nm.setdefault(int(a),b.strip()[:14])
s=g[g.index('regs to allocate:'):]; al=[int(x) for x in re.findall(r' (\d+)(?: \(\d+\))?',s[:s.index('\n')])]
D=dict((int(a),int(b)) for a,b in re.findall(r'(\d+) in (\d+)',g[g.rindex('Register dispositions'):]))
for i,a in enumerate(al):
  if a in P and P[a][1]>int(sys.argv[2]):
    u,l,x=P[a]; print(i,a,nm.get(a,'-'),u,l,int(math.floor(math.log2(u))*u/l*10000),D.get(a,'MEM'),re.sub(r'.*(crosses \d+ calls).*',r'\1',x[:200]) )
if 1:
  bf={}; 
  for m in re.finditer(r'Basic block (\d+)[^\n]*?freq (\d+)',t): bf[int(m.group(1))]=int(m.group(2))
  fr={}; cur=None
  for ins in re.split(r'\n(?=\()',t):
    m=re.match(r'\((insn|jump_insn|call_insn)\S* (\d+) (\d+) (\d+)(?:/\S*)? (\d+)',ins) 
    if ins.startswith('(note') and 'BASIC_BLOCK' in ins: cur=int(re.search(r'bb (\d+)',ins).group(1)); continue
    if not re.match(r'\((insn|jump_insn|call_insn)',ins): continue
    b=ins.split('(expr_list')[0].split('(insn_list')[0]
    for r in re.findall(r'\(reg(?:/\w)*:\w+ (\d+)',b): fr[int(r)]=fr.get(int(r),0)+bf.get(cur,0)
  print('FREQ'); 
  for i,a in enumerate(al):
    if a in P and P[a][1]>int(sys.argv[2]):
      u,l,x=P[a]; print(i,a,nm.get(a,'-'),u,l,'f',fr.get(a),'pri %.1f'%(int(math.floor(math.log2(u)))*fr.get(a,0)/l),D.get(a,'MEM'))
