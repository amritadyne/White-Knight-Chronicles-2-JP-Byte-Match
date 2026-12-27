from pad import *
import itertools
z=open(S+'/dl_ffi/dl_m1.c').read(); T=bat.target('00b9e8e8')
i=z.index('static void* sys_alloc('); k=z.index('  if ((int)tbase != -1) {',i); e=z.index('\n}\n',i)+3
body=z[k+len('  if ((int)tbase != -1) {'):e]
# body ends with: "\n  }\n  }\n  \n  return 0;\n}\n"
m=re.search(r'\n  \}\n  \}\n\s*return 0;\n\}\n$',body); body=body[:m.start()]
LIM='mparams.limit != 0 && m->max_footprint + asize > mparams.limit'; SY='sys_348(asize, g_page_ == 0x100000 ? 1024 : 512, (u32)&addr) != 0'
H='static void* sys_alloc(mstate m, size_t nb) { char* tbase = CMFAIL; size_t tsize = 0; flag_t mmap_flag = IS_MMAPPED_BIT; '
AS='size_t asize = granularity_align(nb + TOP_FOOT_SIZE + SIZE_T_ONE); '
G1='{ unsigned addr; if ((%s) || %s) addr = -1; tbase = (char*)addr; tsize = asize; } '%(LIM,SY)
V={}
E='\n  } return 0; }\n'
IT='init_mparams(); '
V['orig']=H+'if (m == mparams.gm) { '+IT+AS+'if (nb < asize) '+G1+'if ((int)tbase != -1) {'+body+'\n } } return 0; }\n'
V['seq']=H+'if (m == mparams.gm) { '+IT+'{ '+AS+'if (nb < asize) '+G1+'} } if (tbase != CMFAIL) {'+body+E
V['seq int']=V['seq'].replace('tbase != CMFAIL','(int)tbase != -1')
V['early']=H+'if (m != mparams.gm) return 0; '+IT+'{ '+AS+'if (nb < asize) '+G1+'} if (tbase != CMFAIL) {'+body+E
V['early2']=V['early'].replace('if (nb < asize)','if (asize > nb)')
V['ret']=H+'if (m == mparams.gm) { '+IT+'{ '+AS+'if (asize <= nb) return 0; '+G1+'} } if (tbase != CMFAIL) {'+body+E
V['ret-1']=H+'if (m == mparams.gm) { '+IT+'{ '+AS+'if (nb >= asize) return 0; '+G1+'} if (tbase == CMFAIL) return 0; {'+body+' } } return 0; }\n'
MM='static char* call_mmap(mstate m, size_t asize) { unsigned addr; if ((%s) || %s) addr = -1; return (char*)addr; }\n'%(LIM,SY)
V['mmap']=MM+H+'if (m == mparams.gm) { '+IT+'{ '+AS+'if (asize > nb) { char* mp = call_mmap(m, asize); if (mp != CMFAIL) { tbase = mp; tsize = asize; } } } } if (tbase != CMFAIL) {'+body+E
V['mmap2']=MM+H+IT+'if (m == mparams.gm) { '+AS+'if (nb < asize) { tbase = call_mmap(m, asize); tsize = asize; } } if (tbase != CMFAIL) {'+body+E
V['mmap3']=V['mmap'].replace('mp != CMFAIL','(int)mp != -1').replace('tbase != CMFAIL','(int)tbase != -1')
V['mmap4']=MM+H+'if (m == mparams.gm) { '+IT+'{ '+AS+'if (nb < asize) { char* mp = call_mmap(m, asize); if (mp != CMFAIL) { tbase = mp; tsize = asize; } } } } if (tbase != CMFAIL) {'+body+E
SRC=[];NM=[]
for n,x in V.items():
    y=z[:i]+x+z[e:]
    for q in (0,20,40,62,80,500,915):
        a,b=cut(y,'00b9e8e8'); SRC.append(y[:a]+''.join('extern int d%d;'%k_ for k_ in range(q))+'\n'+y[a:b]); NM.append((n,q))
if __name__=='__main__':
    r=gos('00b9e8e8',SRC,0); m={}
    for s,s2,k in r: m.setdefault(NM[k][0],[]).append((s,s2,NM[k][1]))
    for k,v in m.items(): print(k,v[:4])
