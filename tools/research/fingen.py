import subprocess,sys
H=open('tools/research/hk_fin_head.cpp').read(); H=H[:H.index('struct hkpConstraintMotor')]
MOT='''struct hkpMotion : hkReferencedObject {
    u8 pad[286 - 8];
    s16 m_gravityFactor;
    hkpMotion(hkFinishLoadedObjectFlag flag) : hkReferencedObject(flag) { if (flag.m_finishing) m_gravityFactor = 0x3f80; }
    virtual void k0();
};
'''
def gen(a,root,chain,bodies=None,prefix=''):
    t=prefix; prev=root
    for i,c in enumerate(chain):
        b=(bodies or {}).get(i,'')
        t+='struct %s : %s {\n    %s(hkFinishLoadedObjectFlag flag) : %s(flag) {%s}\n    virtual void k%d();\n};\n'%(c,prev,c,prev,b,i+1); prev=c
    t+='''void finishLoadedObject_%(a)08x(void* p, int finishing)
{
    hkFinishLoadedObjectFlag f;
    f.m_finishing = finishing;
    new (p) %(c)s(f);
}
// as ._Z27finishLoadedObject_%(a)08xPvi %(a)08x
'''%{'a':a,'c':prev}
    return t
def tryit(f,t):
    open(f,'w').write(t)
    r=subprocess.run(['python3','tools/try.py',f,'-O2','-fno-strict-aliasing','-fno-exceptions'],capture_output=True,text=True)
    return r.stdout+r.stderr
