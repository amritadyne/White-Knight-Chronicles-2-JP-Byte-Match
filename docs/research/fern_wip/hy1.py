import hz9; from hz9 import *
z=dict(F['00b16bcc'])['0x0d0']; F.clear()
i=z.index('static inline u8* swn('); j=z.index('\n',i)+1; old=z[i:j]; print(old)
a=z.index('switch (ty)'); print(z[a-40:a+300])
E1=['s += l;','s = s + l;','s = l + s;']
ZT=[('u32','u32'),('int','int'),('int','u32'),('u32','int')]
import itertools
IDX=['u32','int']
LOOPS=['for (T i = 0; i < c; i++)','for (T i = 0; i != c; i++)','for (T i = 0; c > i; i++)']
swold=SWS['1'][:-len('if (c) ')]; assert swold in z
SW3={'0':swold,'1':swold.replace('z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4; c = 4;','c = 4; z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4;').replace('z[0] = 4; z[1] = 4; z[2] = 4; c = 3;','c = 3; z[0] = 4; z[1] = 4; z[2] = 4;'),
'2':swold.replace('z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4;','z[3] = 4; z[2] = 4; z[1] = 4; z[0] = 4;').replace('z[0] = 4; z[1] = 4; z[2] = 4;','z[2] = 4; z[1] = 4; z[0] = 4;'),
'3':swold.replace('z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4;','z[0] = z[1] = z[2] = z[3] = 4;').replace('z[0] = 4; z[1] = 4; z[2] = 4;','z[0] = z[1] = z[2] = 4;'),
'4':swold.replace('z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4;','z[0] = sizeof(float); z[1] = sizeof(float); z[2] = sizeof(float); z[3] = sizeof(float);'),
'5':swold.replace('z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4; c = 4;','for (c = 0; c < 4; c++) z[c] = 4;').replace('z[0] = 4; z[1] = 4; z[2] = 4; c = 3;','for (c = 0; c < 3; c++) z[c] = 4;')}
for s,l,t,lp,(zt,ct),nn in itertools.product(SW3,range(3),IDX,range(2),ZT,('u32',)):
  if (l or lp) and s!='0': continue
  n=old.replace('s += l;',E1[l]).replace('for (u32 i = 0; i < c; i++)',LOOPS[lp].replace('T',t)).replace('const u32* z',f'const {zt}* z').replace('u32 c)',f'{ct} c)')
  A_('00b16bcc',f'{s}{l}{t[0]}{lp}{zt[0]}{ct[0]}',z.replace(old,n).replace('u32 z[32]; u32 c = 0;',f'{zt} z[32]; {ct} c = 0;').replace(swold,SW3[s]))
if __name__=='__main__': main()
