from fb2 import *
def mkv(n,i,x,y): return re.sub(r'\};( an = )',r'}\1',c1(X[x],X[y]).replace('@@',PD*n).replace(I0,I2[i]))
if __name__=='__main__':
  for n,i,x,y in ((2,'n0','r','0'),(3,'0','r','0'),(2,'e2','r','0'),(3,'nb','0','0')):
    print(n,i,x,y); raw(mkv(n,i,x,y),n=0)
  for k,v in enumerate((mkv(2,'0','r','0'),mkv(2,'n0','v','0'),mkv(3,'nb','0','0'))): open(S+'/fb_%d.cpp'%k,'w').write(v)
