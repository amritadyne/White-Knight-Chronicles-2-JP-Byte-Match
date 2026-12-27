# wrapg.py ADDR...: f's body as an inline g called from f (result types tried), and early returns as a result variable
import sys,glob,re,os
from rr3 import *
import conv
def forms(z):
    m=re.search(r'(?m)^((?:const |struct )*\w+(?:\s*\*)?)\s*\bf\(([^(){}]*)\) \{',z); 
    if not m: return []
    e=conv.body_end(z,m.end()-1); body=z[m.end():e]; H=z[:m.start()]; T=z[e+1:]; ps=m[2]
    names=[re.search(r'(\w+)\s*$',p)[1] for p in ps.split(',')] if ps.strip() not in('','void') else []
    O=[]
    for g in ('u32','int','u64','bool','long long'):
        for o in ('u32','int','u64','bool',m[1]):
            O.append(H+'static inline %s g(%s) {%s}\n%s f(%s) { return g(%s); }'%(g,ps,body,o,ps,', '.join(names))+T)
        O.append(H+'%s f(%s) { %s r_ = 0; %s x_: return r_; }'%(m[1],ps,g,re.sub(r'return ([^;]+);',r'{ r_ = \1; goto x_; }',body))+T)
        O.append(H+'u32 f(%s) { %s r_ = 0; do { %s } while (0); return r_; }'%(ps,g,re.sub(r'return ([^;]+);',r'{ r_ = \1; break; }',body))+T)
        # nested if/else
        n=body
        k=len(re.findall(r'(if \((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)) return ([^;]+);',n))
        n=re.sub(r'(if \((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)) return ([^;]+);',r'\1 r_ = \2; else {',n); n=re.sub(r'return ([^;]+);',r'r_ = \1;',n)
        O.append(H+'u32 f(%s) { %s r_; %s %s return r_; }'%(ps,g,n,'}'*k)+T)
    return O
if __name__=='__main__':
    for a in sys.argv[1:]:
        F=sorted(set(glob.glob(S+'/best/*%s.cpp'%a)+glob.glob(S+'/keep/*%s.cpp'%a)+glob.glob(S+'/tym/p*%s.cpp'%a)+([S+'/u2/last_%s.cpp'%a] if a in os.environ.get('L','') else [])))
        V=[]
        for f in F: V+=forms(open(f).read())
        V=list(dict.fromkeys(V)); 
        if not V: print(a,'none'); continue
        try: go2(a,V,['-O2'],'u2',int(os.environ.get('W','500')))
        except Exception as e: print(a,repr(e)[:100])
