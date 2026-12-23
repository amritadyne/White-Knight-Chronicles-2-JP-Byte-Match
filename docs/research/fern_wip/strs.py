# strs.py LO-HI: strings referenced through the TOC by unmatched functions in the range
import sys,struct,re,collections; sys.path.insert(0,'tools'); from common import *
F=load_functions(); o=Original(); lo,hi=[int(x,16) for x in sys.argv[1].split('-')]
m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if re.search(r'\bMATCH\b',l)}

opd={}
for i in range(60778):
    c,t=struct.unpack('>II',o.read(0x137ab38+8*i,8)); opd[c]=t
def rd(a,n):
    try: return o.read(a,n)
    except Exception: return b''
def cs(p):
    b=rd(p,60)
    if not b: return
    b=b.split(b'\0')[0]
    if len(b)>=4 and all(32<=c<127 for c in b): return b.decode()
keys=sorted(opd); import bisect
for a in sorted(F):
    if not lo<=a<hi or (a in m and '-a' not in sys.argv): continue
    t=opd.get(a) or opd[keys[bisect.bisect(keys,a)-1]]; L=[]
    w=struct.unpack(f'>{F[a]//4}I',o.read(a,F[a]//4*4))
    for x in w:
        if x>>26==32 and x>>16&31==2:
            d=(x&0xffff)-((x&0x8000)<<1); p=rd(t+d,4)
            if len(p)==4:
                q=cs(struct.unpack('>I',p)[0])
                if q and q not in L: L.append(q)
    if L: print('%08x'%a,F[a],' | '.join(x[:34] for x in L[:6])[:170])
