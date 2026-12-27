# seq.py 'REGEX over ; joined asm' : matched / unmatched functions whose code has the sequence
import sys,re,os
sys.path.insert(0,'tools')
from check import *
F=load_functions(); O=Original()
M={l[:8] for l in open('build/check.log') if ' MATCH ' in l}
def dis(w):
    op=w>>26; d=(w>>21)&31; a=(w>>16)&31; b=(w>>11)&31; x=(w>>1)&0x3ff
    if op==14: return ('li r%d'%d if a==0 else 'addi r%d,r%d'%(d,a))
    if op==31 and x==444 and d==b: return 'mr r%d,r%d'%(a,d)
    if op==30 and (w&0xffff)==0x20: return 'clrldi r%d,r%d'%(a,d)
    if op==18: return 'bl' if w&1 else 'b'
    if op==32: return 'lwz r%d,r%d'%(d,a)
    return '%d_%d'%(op,x if op==31 else 0)
r=[[],[]]
for a in sorted(F):
    if not 16<=F[a]<=4000: continue
    b=O.read(a,F[a]); s=';'.join(dis(int.from_bytes(b[i:i+4],'big')) for i in range(0,len(b)-3,4))+';'
    if re.search(sys.argv[1],s): r['%08x'%a in M].append('%08x:%d'%(a,F[a]))
print('unmatched',len(r[0]),' '.join(r[0][:200])); print('matched',len(r[1]),' '.join(r[1][:40]))
