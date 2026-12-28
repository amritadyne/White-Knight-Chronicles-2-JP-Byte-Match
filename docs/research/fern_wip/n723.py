"random mix of every form of _Getloctxt with dead statements: n723.py ADDR SECS"
import os,sys,random,time; S=os.environ['S']; sys.path.insert(0,S); from n714 import *
G1="s.at(fi) = (char)(col < 127 ? col : 127); an = (int)fi;"
AN=[G1,'char* q_ = s.my(); q_[fi] = (char)(col < 127 ? col : 127); an = (int)fi;','char* q_ = &s.at(fi); *q_ = (char)(col < 127 ? col : 127); an = (int)fi;','char v_ = (char)(col < 127 ? col : 127); s.at(fi) = v_; an = (int)fi;','char& r_ = s.at(fi); r_ = (char)(col < 127 ? col : 127); an = (int)fi;']
LP=[L2,'for (; p[o] != (E)0; ++o) { E c_ = p[o]; E d_ = p[0]; if (c_ == d_) break; }','E y_, z_; for (; p[o] != (E)0 && (y_ = p[o], z_ = p[0], y_ != z_); ++o) ;','for (; p[o] != (E)0 && p[o] - p[0] != 0; ++o) ;','for (; p[o] != (E)0 && p[0] != p[o]; ++o) ;']
G0="if (s.at(fi) != 0) o += s.at(fi);"; GG=[G0,"if (s.at(fi) != 0) { char& r_ = s.at(fi); o += r_; }","if (char k_ = s.at(fi)) o += s.at(fi);","if (s.at(fi)) o += s.at(fi);","if (s.at(fi) != 0) o = o + s.at(fi);"]
G3='|| p[o] != *f)'; HH=[G3,'|| *f != p[o])','|| !(p[o] == *f))']
DC_=list(AD.values())
DD=['{ int k_ = nf + 1; k_++; } ','{ int k_ = p[0] + p[1]; k_++; } ','{ u32 k_ = nf; } ']
SP=['  int an = -2;\n','    bool pre = false;\n','  for (u32 col = 1;','      if (!','    if (!pre','      '+'for (; p[o]']
a=sys.argv[1]; E,px,o={'0102fb0c':('u16',1,'1\n'),'0104e458':('char',0,'2\n#define XS_TIDY_CALL\n')}[a]; R=random.Random(int(time.time())); end=time.time()+float(sys.argv[2]); best=(99,)
while time.time()<end:
  J=[]
  for _ in range(150):
    ch=[R.choice(list(L1s)) if R.random()<.5 else '7']+[R.randrange(n) if R.random()<.4 else 0 for n in (len(AN),len(LP),len(GG),len(HH),len(DC_),len(A3))]; dd=[(R.randrange(len(SP)),R.randrange(len(DD)),R.randint(1,5)) for _ in range(R.randint(0,4))]; w=R.randint(0,4)
    def gf(t):
      l=ch[0]; b='56c'
      for s_,d_ in ((G1,AN[ch[1]]),(G0,GG[ch[3]]),(G3,HH[ch[4]])): assert s_ in t,s_; t=t.replace(s_,d_)
      t=t.replace(DC,DC_[ch[5]]).replace(L3,list(A3.values())[ch[6]])
      for si,di,n in dd: t=t.replace(SP[si],SP[si]+DD[di]*n if SP[si].endswith('\n') else DD[di]*n+SP[si],1)
      t=t.replace(L2,LP[ch[2]]).replace(F1,('{ ' if l in b else '')+DD[0]*w+L1s[l]+(' }' if l in b else ''))
      return EQE+t
    t,sy=mk(a,E,px=px,opt=Bo+o,gf=gf); J.append((t,str((ch,dd,w))))
  import io,contextlib
  with contextlib.redirect_stdout(io.StringIO()): r=run(a,sy,J,['-O2'])
  if r[0][0]<best[0]: best=r[0]; print(best[:2],flush=True); open(S+'/lt_%s_b.cpp'%a,'w').write(J[r[0][2]][0])
  if best[0]==0: break
