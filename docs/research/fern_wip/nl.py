# nl.py N M : next open entries of nnd.txt; nl.py ADDR.. : listing diff against the nearest matched function + its source
import sys,os,re,subprocess,difflib; S=os.environ['S']; sys.path.insert(0,S); sys.path.insert(0,'tools')
L=[l.split() for l in open(S+'/nnd.txt')]; done=set(open(S+'/m_now.txt').read().split())|set(re.findall(r'[0-9a-f]{8}',' '.join(os.listdir(S+'/gm'))))
seen=set(open(S+'/nl_seen.txt').read().split()) if os.path.exists(S+'/nl_seen.txt') else set()
if len(sys.argv[1])<5:
  n=int(sys.argv[1]); out=[x for x in L if x[1] not in done and x[1] not in seen][:n]
  print('\n'.join(' '.join(x) for x in out)); sys.exit()
import bat
for a in sys.argv[1:]:
  x=[l for l in L if l[1]==a][0]; b=x[3]; A=bat.target(a); B=bat.target(b); open(S+'/nl_seen.txt','a').write(a+'\n')
  f=subprocess.run(['grep','-rlE',b,'src','--include=*.cpp','--include=*.c'],capture_output=True,text=True).stdout.split()
  g=subprocess.run(['grep','-rlE','as .* '+b,'src','--include=*.cpp','--include=*.c'],capture_output=True,text=True).stdout.split(); f=g or f
  print('=====',a,'<-',b,x[2],f[:2])
  R=lambda v:[re.sub(r'\br([3-9]|[12]\d|3[01])\b','rN',re.sub(r'-?\d+\(r1\)','S(r1)',i)) for i in v]
  for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,R(B),R(A),False).get_opcodes():
    if t!='equal': print(' @%d -[%s]\n     +[%s]'%(j1,' ; '.join(B[i1:i2]),' ; '.join(A[j1:j2])))
  print('T:',' ; '.join(i for i in A if not re.match(r'(std|ld) r\d+,-?\d+\(r1\)',i)))
  if f:
    s=open(f[0]).read(); k=s.find(b)
    nl=s.split('\n'); i=[q for q,l in enumerate(nl) if b in l]; 
    print('S:','\n'.join(l[:1200] for l in nl[max(0,i[-1]-3):i[-1]+1]))
