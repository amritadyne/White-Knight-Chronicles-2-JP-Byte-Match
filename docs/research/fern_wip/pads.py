import sys,struct,collections; sys.path.insert(0,'tools'); from common import *; import lift,subprocess
F=load_functions();o=Original();m={int(l[:8],16) for l in open('/home/user/land/build/check_base3.log') if 'MATCH' in l}
U=set(lift.UNWIND_RESUME); G=collections.defaultdict(list); tot=0
def mn(w,at):
    op=w>>26; rt,ra,rb=w>>21&31,w>>16&31,w>>11&31; d=lift.s16(w&0xffff)
    r=lambda x:'R' if x>=14 else 'r%d'%x
    if op==18: return ('bl' if w&1 else 'b')+(':RES' if lift.branch_target(at,w) in U else '')
    if op==32: return f'lwz {r(rt)},{"L" if ra==1 else "" }({r(ra)})'
    if op==36: return f'stw {r(rt)},{"L" if ra==1 else ""}({r(ra)})'
    if op==14: return f'addi {r(rt)},{r(ra)}' if ra else f'li {r(rt)}'
    if op==31 and (w>>1&1023)==444: return f'mr {r(ra)},{r(rt)}'
    if op==30: return f'clr {r(ra)},{r(rt)}'
    if op==11: return f'cmpwi {r(ra)}'
    if op==16: return 'bc'
    if w==lift.NOP: return ''
    if w==lift.TOC_RESTORE: return ''
    return 'op%d'%op+('' if op!=31 else '/%d'%(w>>1&1023))
for a,z in F.items():
    if z%4 or a>=0xbd0000 or z>int(sys.argv[1]) or a in m: continue
    w=struct.unpack(f'>{z//4}I',o.read(a,z)); R=[i for i,x in enumerate(w) if x>>26==18 and x&3==1 and lift.branch_target(a+4*i,x) in U]
    if not R: continue
    tot+=1; ks=[]
    # last return or unconditional branch backwards before the first pad
    i=R[-1]; s=max([j for j in range(R[0]) if w[j]==0x4e800020 or w[j]>>26==18 and w[j]&3==0],default=0)+1
    G[' | '.join(x for x in (mn(w[j],a+4*j) for j in range(s,R[-1]+1)) if x)].append((z,a))
print(tot,len(G))
for k,v in sorted(G.items(),key=lambda x:-len(x[1]))[:int(sys.argv[2])]: print(len(v),k[:330],'::',' '.join('%08x:%d'%(a,z) for z,a in sorted(v)[:3]))
T=collections.Counter()
for k,v in G.items():
    if k in ('mr R,r3 | mr r3,R | bl | mr r3,R | bl:RES','mr R,r3 | li r4 | mr r3,R | bl | mr r3,R | bl:RES','mr R,r3 | clr r3,R | bl | mr r3,R | bl:RES'):
        for z,a in v:
            w=struct.unpack(f'>{z//4}I',o.read(a,z)); i=[i for i,x in enumerate(w) if x>>26==18 and x&3==1 and lift.branch_target(a+4*i,x) in U][-1]
            b=[j for j in range(i) if w[j]>>26==18 and w[j]&3==1][-1]; T[k[:22],'%08x'%lift.branch_target(a+4*b,w[b])]+=1
print(T.most_common(20))
import pickle; pickle.dump(dict(G),open('/tmp/claude-0/s/551377546439/scratchpad/pads.pkl','wb'))
