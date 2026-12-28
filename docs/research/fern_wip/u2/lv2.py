from bv import *; import itertools
def src(a):
    for l in open(S+'/best.txt'):
        x=l.split()
        if x[0]==a and len(x)>2: b=x
    return open([d+b[2] for d in(S+'/keep/',S+'/best/',S+'/') if os.path.exists(d+b[2])][0]).read()
def lev(s,cls,base,n,sig,arg,t):
    # n empty levels between cls and base
    if not n: return s
    j=re.search(r'struct %s : (?:public )?%s\b'%(cls,base),s).start(); L='';p=base
    for k in range(n):
        q='%s_%d'%(cls,k); L+='struct %s : %s { %s(%s) : %s(%s) {} };\n'%(q,p,q,sig,p,arg); p=q
    s=s[:j]+L+s[j:]; s=s.replace('struct %s : %s'%(cls,base),'struct %s : %s'%(cls,p),1)
    return s.replace(t%base,t%p)
if __name__=='__main__':
    s=src('00de1b38'); V=[];N=[]
    for a,b,c in itertools.product(range(5),range(4),range(4)):
        if a+b+c>5: continue
        x=lev(s,'St','Sh',a,'int','0',') : %s(0) { m_16 = h->m_16'); 
        x=lev(x,'Hs','Sp',c,'int t','t','Hs() : %s(13)')
        if b:
            x=x.replace('struct Sh : Hs',''.join('struct H%d : %s { };\n'%(k,'Hs' if k==0 else 'H%d'%(k-1)) for k in range(b))+'struct Sh : H%d'%(b-1))
        V.append(x);N.append((a,b,c))
    r,D=bat.score('00de1b38',V,n=8,fl=FL); o=sorted(range(len(r)),key=lambda i:r[i]); print([(r[i],N[i]) for i in o[:10]]); bat.show('00de1b38',D[o[0]],700)
    s=src('00e61da4'); print(len(s)); 
