from pad import *
z=open(S+'/dl_ffi/dl.c').read(); i,j=cut(z,'00b9dac4')
gos('00b9dac4',[z[:j]],700)
F=comp1((9,z[:j]))[1]; bat.show('00b9dac4',bat.norm(bat.parse('\n'.join(F['.fn_00b9dac4']))),9000)
