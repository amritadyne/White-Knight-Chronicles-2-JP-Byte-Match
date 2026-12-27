from pad import *
a=sys.argv[1]; n=int(sys.argv[2]); z=open(sys.argv[3]).read(); i,j=cut(z,a)
x=z[:i]+''.join('extern int d%d;'%q for q in range(n))+'\n'+z[i:j]
gos(a,[x],500)
F=comp1((9,x))[1]; O=bat.norm(bat.parse('\n'.join(F['.fn_'+a]))); bat.show(a,O,int(sys.argv[4]))
