import sys,struct,re,os;sys.path.insert(0,'tools');sys.path.insert(0,os.environ['S'])
import dag; from dag import *; import vmath
class V:
    __slots__=('node','uses')
    def __init__(s,n=None): s.node=n; s.uses=0
def run(a,n,emit):
    W=struct.unpack('>%dI'%(n//4),o.read(a,n)[:n//4*4]); vr={};g={}
    def R(r):
        if r not in vr: vr[r]=V()
        vr[r].uses+=1
        return vr[r]
    out=[]
    for w in W:
        op,rt,ra,rb,rc,xo=w>>26,(w>>21)&31,(w>>16)&31,(w>>11)&31,(w>>6)&31,(w>>1)&0x3ff
        if op==32: g[rt]=(s16(w&0xffff)) if ra==2 else None
        elif op==14: g[rt]=None
        elif op==18 and w&1 or w==0x4e800421: vr={r:v for r,v in vr.items() if r>=20}
        elif op==31 and xo in(103,359):
            k=const(a,g[rb]) if ra==0 and g.get(rb) is not None else None
            vr[rt]=V(('K',k[2:-1]) if k and k[1]=='(' else ('M',k[1:]) if k else None)
        elif op==31 and xo==71: vr[rt]=V()
        elif op==31 and xo in (231,487,199): R(rt)
        elif op==4:
            x=w&0x7ff
            if x==1220 and ra==rb: v=('0',)
            elif x==1156 and ra==rb: vr[rt]=R(ra); continue
            elif x==652: v=('splat%d'%(ra&3),R(rb))
            elif x==908: v=('I',ra-32 if ra&16 else ra)
            elif x in (844,780): v=('J%d'%ra,)
            elif w&63==46: v=('madd',R(ra),R(rc),R(rb))
            elif w&63==47: v=('nmsub',R(ra),R(rc),R(rb))
            elif w&63==42: v=('sel',R(ra),R(rb),R(rc))
            elif w&63==43: v=('perm',R(ra),R(rb),R(rc))
            elif w&63==44: v=('sld%d'%(rc&15),R(ra),R(rb))
            elif x&0x3ff in VX and x-(x&0x400) in VX or x in VX:
                nm=VX.get(x) or VX[x&0x3ff]
                v=(nm,R(rb)) if nm in('rsqrte','re','rfin','rfiz','rfip','rfim','expte','loge') else (nm+(str(ra) if nm in('ctsxs','cfsx','cfux','ctuxs') else ''),)+((R(rb),) if nm in('ctsxs','cfsx','cfux','ctuxs') else (R(ra),R(rb)))
            else: v=('x%d'%x,R(ra),R(rb))
            v=V(v); f=vmath.fold(v)
            if f: v.node=(f[0],)+tuple(f[1])
            vr[rt]=v; out.append(v)
    return out
def show(v):
    names={};defs=[];seen={}
    def c(v):
        if id(v) in seen: return seen[id(v)]
        t=v.node
        if t is None: s=seen[id(v)]='abcdefghijklmnopqrstuvwxyz'[len(names)%26]; names[id(v)]=1; return s
        if t[0]=='0': return '0'
        if t[0] in('K','M'): return t[0]+t[1]
        if t[0]=='I': return 'I%d'%t[1]
        kids=t[1:]
        if t[0][:3]=='sld' and kids[0] is kids[1]: kids=kids[:1]
        s=t[0]+'('+', '.join(c(x) for x in kids)+')'
        if len(s)>30 or v.uses>1 and len(s)>12: seen[id(v)]='$%d'%len(defs); defs.append(seen[id(v)]+' = '+s); return seen[id(v)]
        return s
    r=c(v); return '; '.join(defs) or r
if __name__=='__main__':
    root=sys.argv[1]; C=Counter();FN={}
    for a,n in F.items():
        if a in M or n>30000: continue
        for v in run(a,n,None):
            if re.fullmatch(root,v.node[0]) and dag.size.__call__ is not None:
                sz=[0]
                def cnt(x,s=set()):
                    if x.node is None or id(x) in s or sz[0]>60: return
                    s.add(id(x)); sz[0]+=1
                    for k in x.node[1:]:
                        if isinstance(k,V): cnt(k,s)
                cnt(v,set())
                if sz[0]>60: continue
                k=show(v); C[k]+=1; FN.setdefault(k,{})[a]=n
    for k,c in sorted(C.items(),key=lambda x:-len(FN[x[0]]))[:int(sys.argv[2])]:
        m=min(FN[k].items(),key=lambda x:x[1]); print(len(FN[k]),c,'%08x/%d'%m,k)
