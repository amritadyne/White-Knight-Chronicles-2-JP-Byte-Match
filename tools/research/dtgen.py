import sys,struct,subprocess,bisect,os; sys.path.insert(0,'tools')
from common import Original, load_functions
o=Original(); fs=load_functions()
m=set(int(x,16) for x in open('build/m_base.txt').read().split())
s=open('tools/research/hk_dtor_head.cpp').read()
H=s[:s.index('struct hkStreamReader :')].replace('    void removeReference() const __asm__("fn_00bcc100");','    void removeReference() const __asm__("RR");')
cands=[]
for a,sz in sorted(fs.items()):
    if a<0xbd0000 or sz>140 or sz<60: continue
    w=struct.unpack('>%dI'%(sz//4),o.read(a,sz))
    bls=[i for i,x in enumerate(w) if x>>26==18 and x&1]
    if len(bls)!=1: continue
    i=bls[0]; tgt=a+4*i+(((w[i]&0x3fffffc)^0x2000000)-0x2000000)
    if tgt not in (0xc922e8,0xbcc100,0xbc3a10,0xc9151c): continue
    pre=w[:i]
    if not any((x&0xfc1fffff)==0x90030000 for x in pre): continue   # stw rX,0(r3)
    K=[x&0xffff for x in pre if (x>>26)==32 and (x>>16)&31==3]
    if len(K)!=1: continue
    post=w[i:]
    ns=sum(1 for x in post if (x>>26)==36 and (x&0xffff)==0)
    cands.append((a,sz,K[0],tgt,ns))
print(len(cands)); print(sum(1 for c in cands if c[0] in m)); cands=[c for c in cands if c[0] not in m]
out=[]
for a,sz,K,tgt,ns in cands:
    ok=None
    for L in range(0,4):
        c='dt_%08x'%a
        t=H.replace('"RR"','"fn_%08x"'%tgt)
        prev='hkReferencedObject'
        for j in range(L):
            t+='struct %s_b%d : %s {\n    virtual ~%s_b%d() {}\n    virtual void k%d();\n};\n'%(c,j,prev,c,j,j); prev='%s_b%d'%(c,j)
        t+='struct %s : %s {\n'%(c,prev)+('    u8 pad[%d];\n'%(K-8) if K>8 else '')+'    hkReferencedObject* m_ref;\n    virtual ~%s();\n};\n%s::~%s()\n{\n    if (m_ref) m_ref->removeReference();\n}\n'%(c,c,c)
        t+='// as ._ZN%d%sD2Ev %08x\n'%(len(c),c,a)
        f='build/try/hc/gen/%s_L%d.cpp'%(c,L); os.makedirs('build/try/hc/gen',exist_ok=True); open(f,'w').write(t)
        r=subprocess.run(['python3','tools/try.py',f,'-O2','-fno-strict-aliasing','-fno-exceptions'],capture_output=True,text=True)
        if 'MATCH' in r.stdout: ok=f; break
    print('%08x %d K=%d %x L=%s'%(a,sz,K,tgt,ok), flush=True)
    if ok: out.append((a,ok))
open('build/try/hc/dtgen_hits.txt','w').write(''.join('%08x %s\n'%x for x in out))
