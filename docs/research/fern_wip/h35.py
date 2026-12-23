from h33 import *
import pickle,itertools
R=pickle.load(open(os.environ['S']+'/vl.pkl1','rb'))
def runs(x,a):
    i=x.index(f' fn_{a:08x}('); h,b=x[:i],x[i:]; L=b.split('\n')
    st=lambda s: re.fullmatch(r'    (?:a0->f_([0-9a-f]+)|\(\(vec\*\)\(&a0->f_([0-9a-f]+)\)\)\[0\]) = (?!.*\bfn_).*;',s)
    k=[i for i,s in enumerate(L) if st(s)]
    return h,L,k,st
def sorts(x,a):
    h,L,k,st=runs(x,a); off=lambda s:int(st(s)[1] or st(s)[2],16); out={}
    S0=[L[i] for i in k]
    for nm,o_ in {'asc':sorted(S0,key=off),'vlast':sorted(S0,key=lambda s:(off(s)==0,off(s))),'desc':sorted(S0,key=off,reverse=True),
       'vecfirst':sorted(S0,key=lambda s:('vector' not in s,off(s))),'veclast':sorted(S0,key=lambda s:('vector' in s,off(s)))}.items():
        M=L[:]
        for i,s in zip(k,o_): M[i]=s
        out[nm]=h+'\n'.join(M)
    return out
if __name__=='__main__':
    for a in (0x536fd4,0x537038,0xb64940,0xb649bc,0x288918,0x288890):
        if (a,'1_lib') not in R: continue
        x=R[a,'1_lib'][1]; go(a,{'base':x,**sorts(x,a)},3)
