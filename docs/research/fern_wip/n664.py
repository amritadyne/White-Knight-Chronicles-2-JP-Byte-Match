import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632,aisr
os.environ['R']='0,1,1'
import n662; from n662 import *
def cd(h,w,ai_):
  i=h.index('  void tidy(bool built = false'); j=h.index('\n  }\n',i)+5
  b=h[i:j].replace('tidy(','tidyd('); k=b.index('{')+1
  b=b[:k]+' u32 q_ = n; '+' '.join('q_ = q_ * %d + 1;'%(3+x) for x in range(w))+b[k:]
  return h[:i]+b+h[i:]
lo,hi,st=map(int,os.environ.get('R2','300,640,12').split(','))
J=[]
for ks in os.environ.get('KS',',za,znacp').split(','):
  for cc in (1,):
   for w in map(int,os.environ.get('W','2,6,12,24').split(',')):
    for dn,d in {'d':'  ~Bs() { tidyd(true); }','D':'  '+AI+'~Bs() { tidyd(true); }'}.items():
     h=H2.replace(CC,CC.replace('assign(s','assigni(s'))
     h=ai(cd(h,w,0),ks).replace(TD,d)
     n632.DT={'0':h}; t,sy=mb('b','u32','0')
     for p in range(lo,hi,st): J.append((aisr.app(t,(),'',p),'%s_%d%s_%d'%(ks,w,dn,p)))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    nn,ln=n.rsplit(':',1); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:24]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mp_01055770.cpp','w').write(J[r[0][2]][0])
