import sys; sys.argv=['x']; exec(open(__import__('os').environ['S']+'/hclone.py').read().split('done=0')[0])
def mk(s,a,fix):
    f,t=src[s]; names={}
    for i,(x,y) in enumerate(zip(words(s),words(a))):
        if x!=y and x>>26==18 and x&1: names[f'{tgt(s,i,x):08x}']=f'{tgt(a,i,y):08x}'
    u=re.sub(r'(fn|stub)_([0-9a-f]{8})',lambda m:m[1]+'_'+(f'{a:08x}' if int(m[2],16)==s else names.get(m[2],m[2])),t)
    T={str(k):g(u) for k,g in enumerate(fix)}; r=sorted(E3(a,T))[0]; print(f'{a:08x}',r[0],end=' ')
    if r[0]==0: open(os.path.dirname(f)+'/'+os.path.basename(f).rsplit('_',1)[0]+f'_{a:08x}.cpp','w').write(T[r[1]])
def layer(x,y):
    lo,hi=sorted((x,y)); g=[]
    pad='    char pad_0[%d];\n    Layer %s;\n'%(lo,'first' if lo==x else 'second')
    if hi-lo>384: pad+='    char pad_%x[%d];\n'%(lo+384,hi-lo-384)
    pad+='    Layer %s;\n'%('second' if lo==x else 'first')
    return [lambda u:u.replace('    char pad_0[4372];\n    Layer first;\n    Layer second;\n',pad)]
for a,x,y in ((0x4f195c,5988,3844),(0x4f1bf4,3700,4772),(0x4f1d68,3476,6372),(0x4f2124,3972,5972),(0x4f2298,3956,5956),(0x4f2528,4356,4676),(0x4f27b8,948,5908),(0x4f292c,932,5892),(0x4f2aa0,4388,5940)):
    F=layer(x,y)
    if abs(x-y)<384: F=[lambda u,h=F[0],d=abs(x-y):h(u).replace('data[384]','data[%d]'%d)]
    mk(0x4f11a4,a,F)
mk(0x437734,0x4377d4,[lambda u:u.replace('pad_0[34];\n    s8 bytes[8];\n    u16 f_2a;','pad_0[30];\n    s8 bytes[4];\n    char f_22[10];').replace('i < 8','i < 4').replace('Eight','Four')])
mk(0x437734,0x437874,[lambda u:u.replace('pad_0[34];\n    s8 bytes[8];\n    u16 f_2a;','pad_0[26];\n    s8 bytes[4];\n    char f_1e[14];').replace('i < 8','i < 4').replace('Eight','Four')])
for a,z in ((0x5955b4,'u32 words[51]'),(0x595618,'char bytes[203]')): mk(0x595550,a,[lambda u:u.replace('u32 words[11]',z)])
for a,st,off in ((0x45226c,20,268),(0x4525d8,17,232),(0x4526fc,16,220),(0x452944,14,196)):
    mk(0x452024,a,[lambda u,sz=sz,q=q:u.replace('= 22;','= %d;'%st).replace('r[120]','r[%d]'%(off-172)).replace('struct I { u32 a, b, c; }',sz) for sz in ('struct I { u32 a, b, c; }','struct I { u32 a, b; }','struct I { u32 a, b, c, d; }','struct I { u32 a[5]; }','struct I { u32 a[6]; }','struct I { u32 a[7]; }','struct I { u32 a[8]; }','struct I { u32 a[9]; }','struct I { u32 a[10]; }','struct I { u32 a[11]; }','struct I { u32 a[23]; }') for q in (0,)])
ty=lambda k,z,old:[lambda u,w=w:re.sub(r'(&wanted, )\d',r'\g<1>%d'%k,u).replace(old+' b)',w+' b)') for w in z]
mk(0x3aee0,0x3b130,ty(3,('u16',),'void*')); mk(0x3aee0,0x3b380,ty(1,('u8','bool'),'void*'))
mk(0x3b008,0x3b258,ty(2,('s16',),'int')); mk(0x3b008,0x3b4a8,ty(0,('s8',),'int'))
