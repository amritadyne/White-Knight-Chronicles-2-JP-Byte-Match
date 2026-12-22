import sys,struct,subprocess; sys.path.insert(0,'tools')
from common import Original, load_functions
o=Original(); fs=load_functions()
L=[0x3deb84,0x3ded10,0x3def2c,0x3df148,0x3df398,0x3df5b4,0x3df7c8,0x3e0620,0x3e08b0,0x3e0b80,0x3e0e10,0x3e10a0,0x3e1524,0x3e1740,0x3e1df4,0x3e1fd4,0x3e21b4]
head=open('tools/research/hk_bits_head.cpp').read(); head=head[:head.index('struct bitwords_512')]
def params(a):
    s=fs[a]; w=struct.unpack('>%dI'%(s//4),o.read(a,s))
    K=w[8]&0xffff; N=None; X=0
    for x in w[:24]:
        if x>>16==0x2b84: N=(x&0xffff)+1
        if x>>16 in (0x3863,0x3929): X=x&0xffff
    return K,N,X,('set' if s>=476 else 'test')
def gen(a,mode=0):
    K,N,X,kind=params(a)
    c='bits_%08x'%a
    t='struct %s_words {\n'%c
    if X: t+='    u8 pad[0x%x];\n'%X
    t+='    u16 w[%d];\n};\nstruct %s {\n'%(N//16,c)
    t+=''.join('    int f_%x;\n'%o_ for o_ in range(0,K,4))
    t+='    %s_words* m_bits;\n'%c
    if kind=='test':
        t+='    bool test(int i) const;\n};\nbool %s::test(int i) const\n{\n    if (i < 0 || m_bits == 0)\n        return false;\n    if ((unsigned int)i > %d)\n        throw std::out_of_range("invalid bitset<N> position");\n    return (m_bits->w[(unsigned int)i / 16] >> ((unsigned int)i %% 16)) & 1;\n}\n'%(c,N-1)
        t+='// as ._ZNK%d%s4testEi %08x\n'%(len(c),c,a)
    else:
        t+='    bool set(int i, bool v);\n};\nbool %s::set(int i, bool v)\n{\n    if (i < 0 || m_bits == 0)\n        return false;\n    if ((unsigned int)i > %d)\n        throw std::out_of_range("invalid bitset<N> position");\n    if (v)\n        m_bits->w[(unsigned int)i / 16] |= 1 << ((unsigned int)i %% 16);\n    else\n        m_bits->w[(unsigned int)i / 16] &= ~(1 << ((unsigned int)i %% 16));\n    return true;\n}\n'%(c,N-1)
        t+='// as ._ZN%d%s3setEib %08x\n'%(len(c),c,a)
    return t
if __name__=='__main__':
    for a in L:
        print(hex(a),params(a))
        f='build/try/hc/bits_%08x.cpp'%a
        open(f,'w').write(head+gen(a))
        r=subprocess.run(['python3','tools/try.py',f,'-O2'],capture_output=True,text=True); print('  ',(r.stdout+r.stderr).strip()[:150])
