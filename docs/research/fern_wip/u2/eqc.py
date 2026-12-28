# first eq/ne pointer compare after each: list all (compare:CC(reg)(reg)) per pass; show changes
import re,glob,sys,os
S=os.environ['S']; d=S+'/dmp/'+sys.argv[1]; last=None
for f in sorted(glob.glob(d+'/a.cpp.[0-9]*'),key=lambda f:int(f.split('.')[2])):
    t=open(f).read(); L=re.findall(r'compare:(CC\w*) \(reg((?:/\w)*):SI (\d+)[^\n]*\n? *\(reg((?:/\w)*):SI (\d+)[^\n]*',t)
    k=[(a,b+c,e+g) for a,b,c,e,g in L]
    if k!=last: print(f.split('.')[-1],' '.join('%s:%s,%s'%x for x in k)); last=k
