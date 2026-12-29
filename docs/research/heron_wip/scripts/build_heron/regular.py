# regular.py LO HI N: open functions below a1ff20, most repetitive first
import sys,struct,subprocess,re,glob
elf=open('orig/EBOOT.elf','rb').read()
ph=struct.unpack('>Q',elf[32:40])[0]; n=struct.unpack('>H',elf[56:58])[0]
S=[struct.unpack('>IIQQQQ',elf[ph+i*56:ph+i*56+40]) for i in range(n)]
lo,hi,N=map(int,sys.argv[1:4])
m={l.split()[0] for l in open('build/check_base.log') if 'MATCH' in l}
R=[]
for l in open('config/functions.txt'):
    if l[0]=='#': continue
    p=l.split(); a=int(p[0],16); s=int(p[1],16)
    if a>=0xa1ff20 or p[0] in m or not lo<=s<=hi: continue
    for t,f,o,v,pa,fs in S:
        if t==1 and v<=a<v+fs: off=o+a-v
    w=struct.unpack('>%dI'%(s//4),elf[off:off+s//4*4])
    op=[x>>26 for x in w]
    br=sum(1 for x in w if x>>26==16 or (x>>26==18 and not x&1)); vec=sum(1 for x in w if x>>26==4 or (x>>26==31 and (x>>1&0x3ff) in(103,231,7,39,71,135,167,199)))
    sh=set(zip([ (x>>26, x&0x7fe if x>>26 in(31,63,59,4) else 0) for x in w][:-2],op[1:],op[2:]))
    R.append((len(sh)/len(w)+br/len(w)*2+vec/len(w),p[0],s,br,vec))
R.sort(); print(len(R))
for r in R[:N]: print('%s %d br%d vec%d %.2f'%(r[1],r[2],r[3],r[4],r[0]))
