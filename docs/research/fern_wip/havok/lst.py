# lst.py ADDR [A B]: compact listing with branch targets as labels and callee addresses
import sys,re,struct; from classgen import *; import bat
a=int(sys.argv[1],16); fs=load_functions(); fs=fs if isinstance(fs,dict) else dict(fs); n=fs[a]; n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n)
o=Original(); c=o.read(a,n); import subprocess,os,glob,tempfile
W=[struct.unpack_from('>I',c,i)[0] for i in range(0,n,4)]
f=tempfile.mktemp(dir=os.environ['S']); open(f,'wb').write(c)
G=glob.glob('tools/ppu-gcc/bin/*objdump')[0]
t=subprocess.run([G,'-D','-b','binary','-m','powerpc:common64','-EB',f],capture_output=True,text=True).stdout; os.remove(f)
D={}
for l in t.split('\n'):
  m=re.match(r'\s*([0-9a-f]+):\s+(?:[0-9a-f]{2} ){4}\s*(.*)',l)
  if m: D[int(m[1],16)//4]=re.sub(r'\s+',' ',m[2])
L=set(); T={}
for i,w in enumerate(W):
  op=w>>26
  if op==18: d=w&0x3fffffc; d-=(d&0x2000000)<<1
  elif op==16: d=w&0xfffc; d-=(d&0x8000)<<1
  else: continue
  T[i]=(i+d//4, w&1)
  if not w&1: L.add(i+d//4)
A,B=(int(x) for x in sys.argv[2:4]) if len(sys.argv)>3 else (0,len(W)); out=[]
for i in range(A,min(B,len(W))):
  s=D.get(i,'%08x'%W[i])
  if s in('nop',) or s.startswith('ld r2,40'): continue
  if i in T: k,l=T[i]; s=re.sub(r'(0x)?[0-9a-f]+( <.*)?$','%08x'%(a+k*4) if l else 'L%d'%k,s)
  s=re.sub(r'\br(\d+)',r'\1',s) if 0 else s
  if i in L: out.append('\nL%d:'%i)
  out.append(s)
print(';'.join(out).replace(';\n','\n').replace(':;',': '))
