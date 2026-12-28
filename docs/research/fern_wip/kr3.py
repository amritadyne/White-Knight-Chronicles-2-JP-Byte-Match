import os;S=os.environ['S'];t=open(S+'/kr2.py').read()
t=t.replace("exec(compile(t,'x','exec'))","")
exec(t)
i=t.index("_f=["); j=t.index("_2=[")
nf='''_f=['const float x = E(v,0), y = E(v,1), w = E(v,2); float m = ab(x); const float ay = ab(y), aw = ab(w); ','float m = E(v,0), y = E(v,1), w = E(v,2); m = ab(m); y = ab(y); w = ab(w); ','float m = ab(E(v,0)); float ay = ab(E(v,1)); float aw = ab(E(v,2)); ','float t_[3]; t_[0] = ab(E(v,0)); t_[1] = ab(E(v,1)); t_[2] = ab(E(v,2)); float m = t_[0]; const float ay = t_[1], aw = t_[2]; ','const float ax = ab(E(v,0)), ay = ab(E(v,1)), aw = ab(E(v,2)); float m; m = ax; ']
_1=['if (m > Y_) { k = 1; a = 0; m = Y_; } ','if (Y_ < m) { m = Y_; k = 1; a = 0; } ','if (m > Y_) { b = 0; k = 1; m = Y_; } ']
'''
t2=t[:i]+nf+t[j:]
t2=t2.replace("x > w","m > W_").replace("w < x","W_ < m").replace("x = w;","m = W_;").replace("X.append((d+f if o==0 else f+d)+p+bb+q)","X.append(((d+f if o==0 else f+d)+p+bb+q).replace('Y_','y' if _f.index(f)==1 else 'ay').replace('W_','w' if _f.index(f)==1 else 'aw').replace('b = 0; k','a = 0; k'))").replace('kr2','kr3')
exec(compile(t2,'x','exec'))
