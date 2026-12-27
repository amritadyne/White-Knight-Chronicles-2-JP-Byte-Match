import os,re,subprocess,shutil
S=os.environ['S']; FL=os.environ['FL'].split()
def tr(a,t):
    f='build/try/g_%s.cpp'%a; open(f,'w').write(t+'\n// as .fn_%s %s\n'%(a,a)); r=subprocess.run(['python3','tools/try.py',f]+FL,capture_output=True,text=True); o=(r.stdout+r.stderr).strip()
    print(o[-300:]); os.remove(f)
    if '100.00% MATCH' in o: open(S+'/gm/hk3_%s.cpp'%a,'w').write(t if t.endswith('\n') else t+'\n')
if __name__=='__main__':
    G='/home/user/land/src/game/'
    c=open(G+'hkpBvTreeAgent_closest.cpp').read(); p=open(G+'hkpBvTreeAgent_penetrations.cpp').read()
    tr('00da60b8',c.replace('fn_00dab4c8(void* t, ','fn_00da60b8('))
    tr('00da5d08',p.replace('fn_00dabff8(void* t, ','fn_00da5d08('))
    x=open(G+'hkpCharacterProxy_phantomRemoved.cpp').read()
    for ea in ['== p) m.removeAt','== p) m.removeAt']:
        y=x.replace('fn_00ef6640(','fn_00ef67e8(').replace('int z[29]','int z[26]').replace('type == 2','type == 1').replace('+ 12)','+ 8)').replace('hkArray<hkpRootCdPoint> manifold; hkArray<void*> bodies; int y[3];','hkArray<hkpRootCdPoint> manifold; hkArray<void*> bodies;')
    print(y[-700:])
    tr('00ef67e8',y)
    k=open(G+'hkpConstraintConstructionKit.cpp').read(); i=k.index('extern "C" {\nint fn_00e719d8')
    tr('00e71f80',k[:i]+'extern "C" {\nint fn_00e71f80(Kit* t, const hkVector4& v, int k) { t->s->commands.pushBack(5); t->s->commands.pushBack(k); int i = t->s->data.getSize(); t->s->data.pushBack(v); t->ang[k] = 1; return i; }\n}\n')
