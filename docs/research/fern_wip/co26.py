from co25 import *
if __name__=='__main__':
  J=[(m24(a,q,i,e,t,'g'),a+q+i+str(e)+t) for a in '12345678qstu' for q in 'abcdegklABE' for i in '0r' for e in (0,1) for t in ('iuuu','iuui')]
  print(len(J)); runj2(J,top=30)
