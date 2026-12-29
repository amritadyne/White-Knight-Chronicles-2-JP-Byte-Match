import subprocess,re
s=open('build/try/vv0.cpp').read()
h='int Vm::bd(const Wo* w, int fs, u32 nk, Jq* q, Sem* s, void* b_) { const Vb* const VQ = this; const int nj = nk;'; assert h in s
A='((const Vb*)this)->gx'; B='((const Vb*)this)->Vb::bc'
def go(n,hd,a,b):
  t=s.replace(h,hd).replace(A,a).replace(B,b); m='_ZN2Vm2bdEPK2WoijP2JqP3SemPv'
  if 'u32 th' in hd: t=t.replace('._ZN2Vm2bdEPK2WoijP2JqP3SemPv','._Z2bdjPK2WoijP2JqP3SemPv'); m='_Z2bdjPK2WoijP2JqP3SemPv'
  open('build/try/vv.cpp','w').write(t); r=subprocess.run('python3 $S/sbx.py 00f55ff8 %s build/try/vv.cpp > $S/t2 2>&1; grep -c "\\*" $S/t2; python3 $S/sbo.py | cut -c1-150 | head -5'%m,shell=True,capture_output=True,text=True).stdout; print(n,r[:500].replace('\n',' | '))
f='int bd(u32 th, const Wo* w, int fs, u32 nk, Jq* q, Sem* s, void* b_) { '
V='const Vb* const V1 = (const Vb*)th; '; N='const int nj = nk;'

m='int Vm::bd(const Wo* w, int fs, u32 nk, Jq* q, Sem* s, void* b_) { '
U='const u64 V6 = (u32)this; const Vb* const V1 = (const Vb*)(u32)V6;'
import sys
T=[l.split('|') for l in open(sys.argv[1]).read().strip().split('\n')]
for n,h2,a,b in T: go(n,m+h2+N,a,b)
