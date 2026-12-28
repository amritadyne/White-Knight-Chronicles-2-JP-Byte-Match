import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n502; from n502 import *
F0='float f = o(a) + e(a) * (n.s[0] / 65535.0f); float g = o(a) + e(a) * (n.s[1] / 65535.0f);'; assert F0 in b2
X={'oe':F0,'eo':'float f = e(a) * (n.s[0] / 65535.0f) + o(a); float g = e(a) * (n.s[1] / 65535.0f) + o(a);','so':'float oo = o(a), ee = e(a); float f = ee * (n.s[0] / 65535.0f) + oo; float g = ee * (n.s[1] / 65535.0f) + oo;','se':'float ee = e(a), oo = o(a); float f = ee * (n.s[0] / 65535.0f) + oo; float g = ee * (n.s[1] / 65535.0f) + oo;','xe':'float f = (n.s[0] / 65535.0f) * e(a) + o(a); float g = (n.s[1] / 65535.0f) * e(a) + o(a);','ox':'float f = o(a) + (n.s[0] / 65535.0f) * e(a); float g = o(a) + (n.s[1] / 65535.0f) * e(a);','fn':'float f = n.sp(0, a, e, o); float g = n.sp(1, a, e, o);','fn2':'float f = n.sp2(0, a, e, o); float g = n.sp2(1, a, e, o);','ar':'float f = (&o.q)[0], g; f = o(a) + e(a) * (n.s[0] / 65535.0f); g = o(a) + e(a) * (n.s[1] / 65535.0f);','fs':'float fr[2]; fr[0] = n.s[0] / 65535.0f; fr[1] = n.s[1] / 65535.0f; float f = o(a) + e(a) * fr[0], g = o(a) + e(a) * fr[1];'}
J=[]
for (xn,x),rn,i in itertools.product(X.items(),('b','c'),(0,1,2,4,5,10)):
  J.append((b2.replace(F0,x).replace(rr,Rr[rn])+W2.replace('@B',Bx_[i]),xn+rn+str(i)))
if __name__=='__main__':
  A={}; 
  for z_ in run('01023df0',s,J,HK): A[J[z_[2]][1]]=[z_[0]]
  JJ=[(t,n) for t,n in J if n.endswith(('b4','c4'))]; B={}
  for z_ in run('01022dc8',SY2,JJ,HK): B[JJ[z_[2]][1][:-1]]=z_[0]
  print(sorted((v[0],B.get(re.sub(r'\d+$','',k)),k) for k,v in A.items())[:24]); print(B)
