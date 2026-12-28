import re,sys,os; S=os.environ['S']
t=open(S+'/kp1.py').read()
t=t.replace("w=sys.argv[1]\n","w=sys.argv[1]; o1=sys.argv[2]\n",1)
t=t.replace("print(len(J)); ev(J,out='hp/kp1'+w,top=5); raw(open(S+'/hp/kp1%s.cpp'%w)","""
def rf(s):
  for x in (r'(\\w+(?:\\[\\d\\])?(?:\\(\\d\\))?)\\.at\\(',):
    s=re.sub(x,r'((UF&)\\1).f(',s)
  return s
def fx(s,k):
  b=s.index('\\nSR R3::det' if w=='d' else '\\nstruct R3'); h,q=s[:b],s[b:]
  if k==1: q=re.sub(r'((?:\\bcol\\(\\w\\)|\\b\\w+(?:\\[\\d\\]|\\.[abc])?))\\.at\\((\\w+)\\)',r'((UF&)\\1).f[\\2]',q)
  if k==2: h=h.replace('return ((float*)&q)[i]','return ((UF&)q).f[i]').replace('return ((const float*)&q)[i]','return ((const UF&)q).f[i]')
  if k==3: h=h.replace('return ((float*)&q)[i]','return ((UF&)*this).f[i]').replace('return ((const float*)&q)[i]','return ((const UF&)*this).f[i]')
  if k==4: h=h.replace('return ((float*)&q)[i]','return ((UF*)&q)->f[i]').replace('return ((const float*)&q)[i]','return ((const UF*)&q)->f[i]')
  return h+q
J=[(fx(a,k),(k,)+n) for a,n in J for k in range(1,5) if w=='d' or (n[4]==0 and n[3]==0 and n[5]==0)]
print(len(J)); ev(J,out='hp/kp2'+w,top=5); raw(open(S+'/hp/kp2%s.cpp'%w)""")
exec(compile(t,'kp2','exec'))
