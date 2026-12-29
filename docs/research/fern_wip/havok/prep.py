import os,re,shutil
S=os.environ['S']; Y={}
for l in open(S+'/qsyms.txt'):
    if l.strip(): a,y=l.split(None,1); Y[a]=y.strip()
sym=open('config/symbols.txt').read(); add=[];n=0
for f in sorted(os.listdir(S+'/qout')):
    a=re.search(r'[0-9a-f]{8}',f)[0]
    if a not in Y or f not in Y[a]: print('nosym',f); continue
    n+=1
    d='src/game/'+f
    if not os.path.exists(d): shutil.copy(S+'/qout/'+f,d)
    if not re.search(r'(?m)^%s\b'%a,sym): add.append('%s %s'%(a,Y[a]))
for a,y in Y.items(): # multi: several functions in one file
    f=y.split(':')[0].split('/')[-1]
    if a not in f and os.path.exists(S+'/qout/'+f) and not re.search(r'(?m)^%s\b'%a,sym): add.append('%s %s'%(a,y))
if add: open('config/symbols.txt','a').write('\n'.join(add)+'\n')
fl=open('config/flags.txt').read()
for g in ("src/game/hk3_00cee480.cpp -O3 -fno-strict-aliasing -fno-exceptions -fno-section-anchors\n","src/game/hk3_00ca973c.cpp -O3 -fno-strict-aliasing -fno-exceptions -fno-section-anchors\n","src/game/ehd_*.cpp -O2\n","src/game/hkr_*.cpp -O2 -fno-strict-aliasing -fno-exceptions -fno-section-anchors\n"):
    if g not in fl: fl=fl.replace("src/game/hk3_*.cpp ",g+"src/game/hk3_*.cpp ",1)
open('config/flags.txt','w').write(fl); print(n,'files',len(add),'added')
