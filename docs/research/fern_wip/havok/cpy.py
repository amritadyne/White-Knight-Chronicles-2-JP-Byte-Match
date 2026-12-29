# functions with 'mr rN,rP' (rN volatile 5-12, rP a parameter 3-10) where rN is only the base of 'addi rM,rN,imm' and rP is still used after as a base
import struct,os; from classgen import *; import bat
fs=load_functions(); fs=fs if isinstance(fs,dict) else dict(fs); o=Original(); M=set(l.strip().lower() for l in open(os.environ['S']+'/m_now.txt'))
for a in sorted(fs):
  if not 0xa1ff20<=a<0x1024000: continue
  n=fs[a]; n=n[0] if isinstance(n,(tuple,list)) else n; n=getattr(n,'size',n)
  if n<100: continue
  c=o.read(a,n); W=[struct.unpack_from('>I',c,i)[0] for i in range(0,n,4)]
  for i,w in enumerate(W[:60]):
    if w>>26==31 and (w>>1&0x3ff)==444 and (w>>21&31)==(w>>11&31):
      p=w>>21&31; r=w>>16&31
      if not(3<=p<=10 and 5<=r<=12 and r!=p): continue
      br=0; ok=pu=0
      for x in W[i+1:i+60]:
        op=x>>26; A=x>>16&31; D=x>>21&31
        if op==16: br=1
        if op==18 and x&1: break
        if op==14 and A==r and br: ok=1; break
        if op in(32,34,40,42,48) and D==r: break
      if not ok: continue
      for x in W[i+1:i+60]:
        op=x>>26; A=x>>16&31
        if op==18 and x&1: break
        if op in(32,34,40,42,48) and A==p: pu=1
      if pu: print('%08x'%a,'M' if '%08x'%a in M else '-',i,'r%d<-r%d'%(r,p),'%x'%n); break
