# fx.py SECS SEED ADDR: climb with the search's own forms added (mid, element, declarations)
import sys; BR9=sys.argv[1:]; sys.argv=['x','1']
import f20,fg,fv,ast,re
from f20 import *
from fg import grow_src,AXG
src_=open(S+'/u2/mid.py').read(); ex_=src_[src_.index("M='{ u32"):src_.index("J=list(")]; ns={}; exec(ex_,ns)
MS,ES,IS,M_,E_,I_=ns['MS'],ns['ES'],ns['IS'],ns['M'],ns['E'],ns['I']
MS=MS+['{ u32 half = hi - lo; half >>= 1; mid = lo + half; }','{ u32 d = hi - lo; mid = lo + (d >> 1); }','{ u32 d = hi - lo; u32 h = d >> 1; mid = lo + h; }','{ u32 h = hi; h -= lo; h >>= 1; mid = lo + h; }','{ const u32 half = (hi - lo) / 2; mid = lo + half; }','{ u32 l = lo; u32 half = (hi - l) >> 1; mid = l + half; }','{ u32 h = hi, l = lo; mid = l + ((h - l) >> 1); }','mid = half_(lo, hi);','mid = lo + half2_(hi - lo);','mid = lo + half3_(lo, hi);']
HF='static inline u32 half_(u32 a, u32 b) { return a + ((b - a) >> 1); }\nstatic inline u32 half2_(u32 a) { return a >> 1; }\nstatic inline u32 half3_(u32 a, u32 b) { return (b - a) >> 1; }\nstruct cache_entry'
DC=['','int']  # comparison order lo<=hi
def ext(f):
    def h(k):
        s=f(k[:-3])
        if s is None or M_ not in s or E_ not in s or I_ not in s: return None
        s=s.replace(M_,MS[k[-3]]).replace(E_,ES[k[-2]]).replace(I_,IS[k[-1]])
        return s.replace('struct cache_entry',HF,1) if 'half' in MS[k[-3]] and '_(' in MS[k[-3]] else s
    return h
if __name__=='__main__':
    a=BR9[2]; R3=[dict.fromkeys(range(len(x))) for x in (MS,ES,IS)]
    if a in CFG: f,ax=mk(a),AX2; nm=a
    elif a=='00bee708': f,ax=mkv(a),AXV; nm='00bd4e7c'
    else: fg.CUR[0]=a; f,ax=grow_src,AXG; nm='00bd4e7c'
    K=[ast.literal_eval(l) for l in open(S+'/b5_%s.txt'%a)] if os.path.exists(S+'/b5_%s.txt'%a) else []
    K=[k for k in K if len(k)==len(ax)]; n0=BR9[3:]
    if n0: K+=[ast.literal_eval(n0[0])]
    ST=[k+(m,0,0) for k in K[:12] for m in range(len(MS))]
    fa=a+'x'; import c57
    T0=bat.target; bat.target=lambda x:T0(x[:8]); c57.bat.target=bat.target
    climb5(fa,nm,ext(f),ax+R3,ST,float(BR9[0]),seed=int(BR9[1]))
