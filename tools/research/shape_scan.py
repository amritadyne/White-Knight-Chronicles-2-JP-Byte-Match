import sys,struct; sys.path.insert(0,'tools')
from common import Original, load_functions
o=Original(); fs=load_functions()
m=set(int(x,16) for x in open('build/m_base.txt').read().split())
def norm(a):
    s=fs[a]; w=struct.unpack('>%dI'%(s//4),o.read(a,s)); out=[]
    for x in w:
        op=x>>26
        if op in (16,18): x&=0xfc000003
        elif op in (32,36,40,44,48,52,14,15,10,11,24,25,34,38): x&=0xffff0000  # D-form imm
        elif op==58 or op==62: x&=0xffff0003
        out.append(x)
    return tuple(out)
if __name__=="__main__":
    seeds=[int(x,16) for x in sys.argv[1].split(',')]
    keys={}
    for a in seeds: keys.setdefault(norm(a),a)
    for a,s in sorted(fs.items()):
        if a in m or s not in set(fs[x] for x in seeds): continue
        n=norm(a)
        if n in keys: print('%08x %d like %08x'%(a,s,keys[n]))
