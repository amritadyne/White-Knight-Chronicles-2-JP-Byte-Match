import sys,os,re,pickle
sys.argv=['x']
from randperm import *
import randperm as R_, permute as P
from common import *
import glob
def refs(code):
    """pointer params -> references"""
    out=[]
    m=re.search(r'(?m)^(\S.* fn_[0-9a-f]{8}\()(.*)(\)(?: throw\(\))? \{)$',code)
    if not m: return out
    ps=re.findall(r'(\w+)\* (a\d+)(?=,|$)',m.group(2)); ps=[p for p in ps if p[0]!='void']
    body=code[m.end():]
    def one(sel):
        b=body; h=m.group(2)
        for t,n in sel:
            h=h.replace(f'{t}* {n}',f'{t}& {n}'); b=re.sub(rf'\b{n}->',f'{n}.',b); b=re.sub(rf'(?<!&)\b{n}\b(?!\.)',f'(&{n})',b)
        return code[:m.start()]+m.group(1)+h+m.group(3)+b
    for p in ps:
        if re.search(rf'\b{p[1]} = |\b{p[1]}\+\+|\(int\)\({p[1]}\) (?:!=|==) \(int\)\(0\)',body): continue
        out.append((p[1],one([p])))
    if len(out)>1: out.append(('all',one([p for p in ps if p[1] in [x[0] for x in out]])))
    return out
if __name__=='__main__':
    import beam, lift as L, struct, subprocess
    o=Original();F=load_functions();AR=L.arity_finder(o,F)
    A=pickle.load(open(os.environ['S']+'/grp.pkl','rb'))
    texts={}
    for a in A:
        n=F[a]
        try: r=L.lift(a,struct.unpack('>%dI'%(n//4),o.read(a,n)),AR)
        except Exception: r=None
        if not r: continue
        texts[a,'']=L.file_text([],r[2],[(a,r[0],r[1])])
        for k,c in refs(r[1]): texts[a,k]=L.file_text([],r[2],[(a,r[0],c)])
    print(len(texts))
    res=compile_texts(texts,{k:P.flags_at(k[0]) for k in texts}); best={}
    for (a,k),q in res.items():
        if isinstance(q,str) or q is None: best.setdefault(a,{})[k]='E'; continue
        ob=Object(q)
        for nm,sec,st,sz in ob.functions():
            if nm==f'.fn_{a:08x}':
                s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); best.setdefault(a,{})[k]=0 if s[2] else s[0]
    pickle.dump((best,texts),open(os.environ['S']+'/refs.pkl','wb'))
    nb=0
    for a,b in best.items():
        v={k:x for k,x in b.items() if k and x!='E'}
        if v and min(v.values())<(b.get('') if b.get('')!='E' else 9e9): nb+=1; print('%08x'%a,b)
    print('better',nb,'of',len(best))
