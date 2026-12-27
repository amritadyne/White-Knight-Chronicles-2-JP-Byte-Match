import sys,struct,bisect
sys.path.insert(0,'tools')
import hkrefl as H
from common import *
from check import compile_texts,compare,reloc_masks
o,fs=Original(),load_functions(); b=o.read(*OPD); tocs=dict(struct.unpack_from('>II',b,i) for i in range(0,len(b)-7,8)); st=sorted(tocs)
def events(a):
    toc=tocs.get(a)
    if toc is None: toc=tocs[st[min(bisect.bisect(st,a),len(st)-1)]]
    return H.walk(o,a,fs[a],toc)[0]
def score(T,flags=H.FLAGS):
    r=compile_texts(T,flags.split()); out=[]
    for k,x in r.items():
        a=int(k[0],16)
        if isinstance(x,str): out.append((-1,k,x[-300:])); continue
        ob=Object(x)
        for name,sec,s,size in ob.functions():
            if name==H.SYMBOL:
                f,ex=compare(ob.section_bytes(sec)[s:s+size],o.read(a,fs[a]),reloc_masks(ob,sec,s,size)); out.append((round(f,2),k,ex))
    return sorted(out,key=lambda z:-z[0])
