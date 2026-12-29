import sys; sys.path.insert(0,'tools'); from classgen import *; import bisect,struct
o=Original(); T=toc_bases(o); K=sorted(T); print(len(K),len(set(T.values())))
for a in sys.argv[1:]:
  x=int(a,16); i=bisect.bisect_left(K,x); lo=[K[j] for j in range(max(0,i-3),i)]; hi=[K[j] for j in range(i,min(len(K),i+3))]
  print(a, x in T and hex(T[x]), [(hex(k-x),hex(T[k])) for k in lo+hi])
