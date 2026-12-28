import sys,os,re; GR9=sys.argv[1:]; 
from tdmp import dump; S=os.environ['S']
def show(n):
    d=S+'/dmp/'+n; last=None
    for f in sorted((x for x in os.listdir(d) if '.t' in x),key=lambda f:int(re.search(r'\.t(\d+)\.',f)[1])):
        t=open(d+'/'+f).read(); L=[]
        for m in re.finditer(r'(\w+)_(\d+) = [\w.]+_\d+ >> 1;(?:\s*#[^\n]*\n)*',t):
            v=m[2]; n2=re.search(r'= (\w+)_(\d+) \+ \w+_%s;|= \w+_%s \+ (\w+)_(\d+);'%(v,v),t); L.append((m[1],v,n2 and (n2[1] or n2[3],n2[2] or n2[4])))
        if L and L!=last: print(f.split('.')[-1],L); last=L
if __name__=='__main__':
    dump(open(GR9[0]).read(),GR9[1]); show(GR9[1])
