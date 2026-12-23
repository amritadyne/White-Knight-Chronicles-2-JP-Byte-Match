import sys,struct,re;sys.path.insert(0,'tools');from common import *
s16=lambda x:x-65536 if x&32768 else x
from collections import Counter
o=Original();F=load_functions(); sys.setrecursionlimit(9000)
b=o.read(*OPD); T={struct.unpack('>I',b[i:i+4])[0]:struct.unpack('>I',b[i+4:i+8])[0] for i in range(0,len(b),8)}; ks=sorted(T); import bisect
M=set(int(x,16) for x in re.findall(r'(?m)^([0-9a-f]{8}).*MATCH',open('/home/user/land/build/check_base7.log').read()))
def toc(a): return T.get(a) or T[ks[max(0,bisect.bisect_right(ks,a)-1)]]
VX={10:'add',74:'sub',1220:'xor',1156:'or',1028:'and',1092:'andc',1034:'max',1098:'min',140:'mrgh',396:'mrgl',198:'cmpeq',454:'cmpge',710:'cmpgt',966:'cmpb',1284:'nor',330:'rsqrte',266:'re',388:'slw',644:'srw',900:'sraw',128:'adduwm',970:'ctsxs',842:'cfsx',778:'cfux',906:'ctuxs',134:'cmpequw',646:'cmpgtuw',902:'cmpgtsw',522:'rfin',586:'rfiz',650:'rfip',714:'rfim',394:'expte',458:'loge'}
def const(a,off):
    try:
        p=struct.unpack('>I',o.read(toc(a)+off,4))[0]; w=o.read(p,16)
        if not 0x1100000<=p<0x1370000: return None
        f=struct.unpack('>4f',w)
        if len(set(struct.unpack('>4I',w)))==1: return 'K(%s)'%(w[:4].hex())
        return 'K'+w.hex()
    except Exception: return None
class Node(tuple):
    __slots__=()
    __hash__=object.__hash__
    __eq__=object.__eq__
def run(a,n,emit):
    pool={}
    def mk(*t):
        k=(t[0],)+tuple(x if isinstance(x,str) else id(x) for x in t[1:])
        if k not in pool: pool[k]=Node(t)
        return pool[k]
    W=struct.unpack('>%dI'%(n//4),o.read(a,n)[:n//4*4]); vr={};g={}
    leaf=[0]
    def L():
        leaf[0]+=1; return 'L%d'%leaf[0]
    def R(r):
        if r not in vr: vr[r]=L()
        return vr[r]
    for w in W:
        op,rt,ra,rb,rc,xo=w>>26,(w>>21)&31,(w>>16)&31,(w>>11)&31,(w>>6)&31,(w>>1)&0x3ff
        if op==32: g[rt]=(s16(w&0xffff)) if ra==2 else None
        elif op in(14,): g[rt]=None
        elif op==18 and w&1 or w==0x4e800421: vr={}
        elif op==31 and xo in(103,359): 
            k=const(a,g[rb]) if ra==0 and g.get(rb) is not None else None
            vr[rt]=k or L()
        elif op==31 and xo==71: vr[rt]=L()
        elif op==4:
            x=w&0x7ff
            if x==1220 and ra==rb: v='0'
            elif x==1156 and ra==rb: v=R(ra)
            elif x==652: v=('splat%d'%(ra&3),R(rb))
            elif x==908: v='I%d'%(ra-32 if ra&16 else ra)
            elif x in (844,780): v='J%d'%ra
            elif w&63==46: v=('madd',R(ra),R(rc),R(rb))
            elif w&63==47: v=('nmsub',R(ra),R(rc),R(rb))
            elif w&63==42: v=('sel',R(ra),R(rb),R(rc))
            elif w&63==43: v=('perm',R(ra),R(rb),R(rc))
            elif w&63==44: v=('sld%d'%(rc&15),R(ra),R(rb))
            elif x&0x3ff in VX and x-(x&0x400) in VX or x in VX:
                nm=VX.get(x) or VX[x&0x3ff]
                v=(nm,R(rb)) if nm in('rsqrte','re','rfin','rfiz','rfip','rfim','expte','loge') else (nm+(str(ra) if nm in('ctsxs','cfsx','cfux','ctuxs') else ''),)+((R(rb),) if nm in('ctsxs','cfsx','cfux','ctuxs') else (R(ra),R(rb)))
            else: v=('x%d'%x,R(ra),R(rb))
            v=v if isinstance(v,str) else mk(*v)
            vr[rt]=v; emit(a,n,v)
def canon(t,names=None,lim=60):
    names={} if names is None else names
    def c(t):
        if isinstance(t,str):
            return names.setdefault(t,'abcdefghijklmnopqrstuvwxyz'[len(names)%26]) if t[0]=='L' else t
        if id(t) in seen: return seen[id(t)]
        s=t[0]+'('+','.join(c(x) for x in t[1:])+')'
        if len(s)>40: seen[id(t)]='$%d'%(len(defs)); defs.append(seen[id(t)]+'='+s); return seen[id(t)]
        return s
    seen={};defs=[]
    r=c(t); return '; '.join(defs)+(' => ' if defs else '')+r
def size(t,seen):
    if isinstance(t,str) or id(t) in seen or len(seen)>50: return 0
    seen.add(id(t)); return 1+sum(size(x,seen) for x in t[1:])
if __name__=='__main__':
    C=Counter();FN={}
    want=set(sys.argv[1].split(','))
    def emit(a,n,v):
        if v[0] in want or '*' in want:
            if size(v,set())>40: return
            k=canon(v); C[k]+=1; FN.setdefault(k,{})[a]=n
    for a,n in F.items():
        if a not in M and n<40000: run(a,n,emit)
    for k,c in sorted(C.items(),key=lambda x:-len(FN[x[0]]))[:int(sys.argv[2])]: 
        m=min(FN[k].items(),key=lambda x:x[1]); print(len(FN[k]),c,'%08x/%d'%m,k)
