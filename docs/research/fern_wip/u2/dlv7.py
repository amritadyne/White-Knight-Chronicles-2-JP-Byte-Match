from dlv import *
z=open(S+'/dl_ffi/dl.c').read(); k='void fn_00b9dac4(mspace msp, void* mem) {'
pad=''.join('extern int d%d;'%q for q in range(21))+'\n'
z=z.replace(k,pad+k)
h=open('include/wkc2_dlmalloc.h').read(); i=h.index('#define unlink_large_chunk'); 
# inline the macro text into the file so it can be varied
m=h[i:h.index('\n}\n',i)+3]
base='#undef unlink_large_chunk\n'+m
ALT=[('base',lambda t:t),('R first',lambda t:t.replace('tchunkptr XP = X->parent;\\\n  tchunkptr R;','tchunkptr R; tchunkptr XP = X->parent;')),('RP loop',lambda t:t.replace('R = *(RP = CP);','R = *CP; RP = CP;')),
('for',lambda t:t.replace('tchunkptr* CP;\\\n      while ((*(CP = &(R->child[1])) != 0) ||\\\n             (*(CP = &(R->child[0])) != 0)) {','tchunkptr* CP;\\\n      while (((*(CP = &(R->child[1]))) != 0) || ((*(CP = &(R->child[0]))) != 0)) {')),
('volatile',lambda t:t.replace('if ((*H = R) == 0)','*H = R; if (R == 0)')),
('F after',lambda t:t.replace('tchunkptr F = X->fd;\\\n    R = X->bk;','tchunkptr F; R = X->bk; F = X->fd;')),
('X->bk',lambda t:t.replace('if (X->bk != X) {\\\n    tchunkptr F = X->fd;\\\n    R = X->bk;','R = X->bk; if (R != X) {\\\n    tchunkptr F = X->fd;'))]
V=[z.replace(k,base.replace(m,f(m))+k) for n,f in ALT]
r=go('00b9dac4',V,0); print([(s,ALT[i][0]) for s,i in r])
F=comp1((99,V[0]))[1]; bat.show('00b9dac4',bat.norm(bat.parse('\n'.join(F['.fn_00b9dac4']))),20000)
