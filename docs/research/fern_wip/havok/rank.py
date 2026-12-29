import subprocess,os,sys,re
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']; L=[l.split() for l in open(S+'/und.txt')]; L=[(a,int(s)) for a,s in L if 380<=int(s)<=int(sys.argv[1])]
def go(x):
  o=subprocess.run(['python3',S+'/lst.py',x[0]],capture_output=True,text=True).stdout
  t=re.sub(r' # \w+','',o); v=len(re.findall(r'\b(v\w+|lvx|stvx|lvewx|stvewx) ',t)); f=len(re.findall(r'\bf(?:m|a|s|n|d|c)\w+ ',t)); b=len(re.findall(r'\bb(?:c|l|n|e|g|\s)\w* ',t)); c=len(re.findall(r'\bbl ',t)); m=len(re.findall('mftb',t)); return x[0],x[1],v,f,b,c,m
with ThreadPoolExecutor(3) as p: R=list(p.map(go,L))
R.sort(key=lambda r:r[1]+12*r[2]+8*r[3]+6*r[4]+30*r[6])
open(S+'/rank.txt','w').write(''.join('%s %d v%d f%d b%d c%d t%d\n'%r for r in R))
