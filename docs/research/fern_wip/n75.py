exec(open(__import__('os').environ['S']+'/n74.py').read().split('R=sorted')[0])
def win(I):
    k=[k for k,y in enumerate(I) if 'stvx' in y][0]; return I[k-12:k+4]
print('=====T',win(T))
for x,n in J:
    if n[0]=='hi' and n[2:] in ((0,0,0,'p'),(0,4,2,'p')):
        I=swd.compf('fn_00bde764',6,x,['-O2','-fno-exceptions','-fpermissive'])[1]; print(n,win(I),[(k,y) for k,y in enumerate(I) if y.startswith('clrldi r2')][:2])
