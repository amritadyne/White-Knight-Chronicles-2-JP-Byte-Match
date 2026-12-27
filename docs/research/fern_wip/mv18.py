import glob,os,re,shutil,bat
S=os.environ['S']; L=set(open(S+'/m_land14.txt').read().split()); have={re.search(r'([0-9a-f]{8})\.cpp',p)[1] for p in glob.glob(S+'/gm/*.cpp') if re.search(r'([0-9a-f]{8})\.cpp',p)}
FS=[('u2_',['-O2']),('hk3_',['-O3','-fno-strict-aliasing','-fno-exceptions']),('o3_',['-O3']),('x2_',['-O2','-fno-exceptions'])]
for d in ('rtok','ltok'):
    for p in sorted(glob.glob(S+'/%s/[0-9a-f]*.cpp'%d)):
        a=os.path.basename(p)[:8]
        if a in L or a in have: continue
        s=open(p).read(); ok=0
        for pre,fl in (FS if a<'00b8b000' else FS[1:2]+FS[:1]):
            try: r,_=bat.score(a,[s],fl=fl)
            except Exception as e: r=[repr(e)[:80]]
            if r[0]==0:
                s2=s if not s.startswith('// flags -') else s[s.index('\n')+1:]
                if pre=='hk3_': s2='// flags: -O3 -fno-strict-aliasing -fno-exceptions\n'+s2
                open(S+'/gm/%s%s.cpp'%(pre,a),'w').write(s2); ok=1; print(d,a,pre); break
        if not ok: print(d,a,'NO',r)
