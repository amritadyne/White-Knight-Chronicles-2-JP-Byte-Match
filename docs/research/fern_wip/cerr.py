# cerr.py LIST|all OUT: lift each function alone; compile; list the errors by kind (functions < 0xbd0000)
import sys,struct,re,multiprocessing; S='/tmp/claude-0/s/551377546439/scratchpad'; sys.path.insert(0,'tools')
from beam import *; import lift, os
from collections import Counter
F=load_functions(); o=Original(); ar=None
def one(L):
    global ar
    if ar is None: ar=lift.arity_finder(o,F)
    T={}; out=[]
    for a in L:
        try: r=lift.lift(a,struct.unpack(f'>{F[a]//4}I',o.read(a,F[a])),ar)
        except Exception as e: out.append((a,'EXC '+repr(e)[:80])); continue
        if r: T[a]=file_text([],r[2],[(a,r[0],r[1])])
    R_=compile_texts(T,{a:P.flags_at(a) for a in T}) if T else {}
    for a,x in R_.items():
        if isinstance(x,str): out.append((a,(re.findall('(?:error|compiler error): (.*)',x) or [x[-80:]])[0]))
    return out,len(T)
if __name__=='__main__':
    L=[int(x[:8],16) for x in open(sys.argv[1])] if sys.argv[1]!='all' else [a for a,z in F.items() if a<0xbd0000 and z%4==0 and z<4*lift.MAX_WORDS]
    C=Counter(); ex={}; n=0; f=open(sys.argv[2],'w')
    with multiprocessing.Pool(int(os.environ.get('J','4'))) as p:
        for out,k in p.imap_unordered(one,[L[i:i+40] for i in range(0,len(L),40)]):
            n+=k
            for a,m in out:
                k=re.sub(r"'[^']*'|\d+",'N',m)[:90]; C[k]+=1; ex.setdefault(k,'%08x'%a+' '+m[:100]); f.write('%08x %s\n'%(a,m[:200]))
    print(n,'lift',sum(C.values()),'fail')
    for k,c in C.most_common(25): print(c,k,'|',ex[k])
