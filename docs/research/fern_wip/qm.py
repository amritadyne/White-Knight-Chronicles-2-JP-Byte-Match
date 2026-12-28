# qm.py FILE NAME FLAGS -- ADDR:REGEX.. CLASS.. : rename classes (+_ADDR0), find symbols by regex on the mangled name, write 'as' lines, try, queue
import sys,re,os,subprocess; S=os.environ['S']; f,name=sys.argv[1:3]; i=sys.argv.index('--'); fl=sys.argv[3:i]; rest=sys.argv[i+1:]
m=[x.split(':',1) for x in rest if re.match(r'[0-9a-f]{8}:',x)]; cl=[x for x in rest if not re.match(r'[0-9a-f]{8}:',x)]
suf=m[0][0]; t=open(f).read()
for k in cl: t=re.sub(r'\b%s\b'%re.escape(k),k+'_'+suf,t)
src='build/try/%s.cpp'%name; open(src,'w').write(t); o=S+'/qm.s'
r=subprocess.run(['tools/ppu-gcc/bin/ppu-lv2-g++']+fl+['-Iinclude','-S','-o',o,src],capture_output=True,text=True); print(r.stderr[:500])
sy=re.findall(r'^\.(\S+):$',open(o).read(),re.M); sy=[s for s in sy if s.startswith(('_Z','fn_'))]; out=[]
for a,rx in m:
  h=[s for s in sy if re.search(rx,s)]
  if len(h)!=1: print(a,rx,'->',h,sy); sys.exit(1)
  out.append((a,h[0]))
t+=''.join('// as .%s %s\n'%(s,a) for a,s in out); open(src,'w').write(t)
r=subprocess.run(['python3','tools/try.py',src]+fl,capture_output=True,text=True).stdout; print(r[:600])
if r.count('MATCH')>=len(m):
  open(S+'/qout/%s.cpp'%name,'w').write(t); q=open(S+'/qsyms.txt').read()
  for a,s in out:
    l='%s src/game/%s.cpp:.%s\n'%(a,name,s)
    if l not in q: q+=l; open(S+'/qsyms.txt','a').write(l)
  print('queued')
