import nv3; from nv3 import *
F.clear()
for n in (912,930,948,966):
    b=open('build/try/sw/00b89410_%d.cpp'%n).read(); b=b[b.index('#include'):b.index('// as')]
    for k in range(4):
        for ps in ('u32 n','int n'):
            s=b.replace('u32 n)',ps+')',1) if ps!='u32 n' else b
            s=s.replace('for (u32 i','for (int i')
            s=re.sub(r'i < \(n >> (\d)\)',lambda m:['i < (int)(n >> %s)','i < (int)((u32)n >> %s)','i < (int)((u32)n / %s)','i < CN%s'][k]%(m[1] if k!=2 else 1<<int(m[1])),s)
            if k==3: s=re.sub(r'for \(int i = 0; i < CN(\d)',r'int c = (u32)n >> \1; for (int i = 0; i < c',s)
            C('00b89410','PvPKv'+('j' if ps=='u32 n' else 'i'),s)
if __name__=='__main__': r=par('00b89410',F['00b89410'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
