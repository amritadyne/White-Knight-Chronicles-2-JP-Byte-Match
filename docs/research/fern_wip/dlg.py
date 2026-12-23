import subprocess,re
S='/tmp/claude-0/s/551377546439/scratchpad/'
L='009264d0 009265f4 009267c8 00926df4 00926f18 0092719c 00927400 009268ec 00926a2c 009272c0 00926b6c 00926cb0 0092782c 00927970 00927ab4 0092703c 00927524'.split()
fn={}; tl=set()
for a in L:
    d=subprocess.run(['bash',S+'dis.sh',a],capture_output=True,text=True).stdout
    d=[re.sub(r'\s+',' ',re.sub(r'#.*','',l[5:])).strip() for l in d.splitlines()]
    i=d.index('bl 0x8f5b1c'); t=int(next(re.match(r'lwz r4,(\d+)\(r31\)',x).group(1) for x in d[i-1::-1] if x.startswith('lwz r4,')))
    j=d.index('bl 0x8f8be4'); idn=int(re.match(r'li r4,(-?\d+)',d[j-1]).group(1)); k=next(q for q in range(j,0,-1) if d[q]=='std r0,848(r1)')
    last=int(next(re.match(r'li r0,(-?\d+)',x).group(1) for x in d[k::-1] if x.startswith('li r0,')))
    tail=[x for x in d[j+1:] if not re.match(r'nop|ld r|addi r1|mtlr|blr|lbzx|stbx|addi r11|b 0x',x)]
    print(a,t,idn,last,tail); fn[a]=(t,idn,last,tail)
import pickle; pickle.dump(fn,open(S+'dlg.pkl','wb'))
