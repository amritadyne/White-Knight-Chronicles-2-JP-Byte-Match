import subprocess,re
s=open('build/try/vv0.cpp').read(); i=s.index('struct Vb : Ob'); j=s.index('int Vm::bd('); k=s.index('// as',j)
body=s[j:k]
loop=re.search(r'inline int bc\(.*?return tot; \}',s,re.S)[0]
gx='static inline int AL(int n) { return (n + 15) & ~15; } void gx(char* b, int nj, Bt& o) const { o.c = (Cd*)b; b += AL(nw * sizeof(Cd)); o.r = (Rs*)b; b += AL(nw * sizeof(Rs)); o.e = (u8*)b; b += AL(v.n); o.h = (Jh*)b; }'
SIG='int bd(const Wo* w, int fs, u32 nk, Jq* q, Sem* s, void* b); };\n'
def run(n,cls,b):
  t=s[:i]+cls+b+s[k:]; open('build/try/vv.cpp','w').write(t)
  r=subprocess.run('python3 $S/sbx.py 00f55ff8 _ZN2Vm2bdEPK2WoijP2JqP3SemPv build/try/vv.cpp > $S/t2 2>&1; grep -c "\\*" $S/t2; python3 $S/sbo.py | cut -c1-120 | head -5',shell=True,capture_output=True,text=True).stdout; print(n,r[:400].replace('\n',' | '))
b=body.replace('((const Vb*)this)->gx','gx').replace('const Vb* const VQ = this;','')
C0='struct Vb : Ob { Ar<Ve*> v; const Ar<Ve*>& gv() const { return v; } };\n'
st=loop.replace('inline int bc(','static inline int bs(const Ar<Ve*>& v, ').replace(') const {',') {',1).replace('const Ar<Ve*>& v = this->v;','').replace('const Ar<Ve*>& v = gv();','')
CB='((const Vb*)this)->Vb::bc('
assert CB in b
run('loop in Vm, gv',C0+'struct Vm : Vb { u16 nw; '+gx+loop.replace('= this->v;','= gv();')+SIG,b.replace(CB,'bc('))
run('loop in Vb',C0.replace(' };\n',loop.replace('= gv();','= this->v;')+' };\n')+'struct Vm : Vb { u16 nw; '+gx+SIG,b.replace(CB,'bc('))
run('static gv()',C0+st+'\nstruct Vm : Vb { u16 nw; '+gx+SIG,b.replace(CB,'bs(gv(), '))
run('static v',C0+st+'\nstruct Vm : Vb { u16 nw; '+gx+SIG,b.replace(CB,'bs(v, '))
run('gx uses gv',C0+st+'\nstruct Vm : Vb { u16 nw; '+gx.replace('v.n','gv().n')+SIG,b.replace(CB,'bs(gv(), '))
pre='const Ar<Ve*>& vr = gv(); '
run('ref first',C0+st+'\nstruct Vm : Vb { u16 nw; '+gx+SIG,b.replace('const int nj = nk;',pre+'const int nj = nk;').replace(CB,'bs(vr, '))
run('ref mid',C0+st+'\nstruct Vm : Vb { u16 nw; '+gx+SIG,b.replace('Bt t;',pre+'Bt t;').replace(CB,'bs(vr, '))
