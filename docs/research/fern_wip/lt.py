"""lt.py ADDR FORM[i],FORM[i]..: write build/try/ke/lt_ADDR.cpp = lift with those forms applied"""
import sys,os,re,pickle; a=int(sys.argv[1],16); names=[x for x in (sys.argv[2] if len(sys.argv)>2 else '').split(',') if x]
sys.argv=['x']; exec(open(os.environ['S']+'/tf.py').read().split('for w in sys.argv')[0])
V=pickle.load(open(os.environ['S']+'/lifts.pkl','rb')); d,c,cs=V[a]
for n in names:
    m=re.fullmatch(r'(.*?)(\d*)',n); r=beam._apply(getattr(F,m[1],None) or getattr(P,m[1]),d,c,cs,a); i=int(m[2] or 0)
    print(n,len(r)); 
    if i<len(r): d,c,cs=r[i]
open(f'build/try/ke/lt_{a:08x}.cpp','w').write(file_text([],cs,[(a,d,c)]))
