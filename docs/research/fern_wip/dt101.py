from dt98 import *
HT='#include "wkc2_hk.h"\n'
if __name__=='__main__':
  a='00c9194c'
  best=[]
  T=open('build/try/sw/00c9194c_2.cpp').read()
  import itertools
  for fl in (['-O2'],['-O2','-fno-strict-aliasing'],['-O2','-fno-exceptions'],['-O2','-fno-exceptions','-fno-strict-aliasing','-fno-gcse'],['-O2','-fno-exceptions','-fno-rtti'],['-O3','-fno-exceptions'],['-O2','-fno-exceptions','-fno-schedule-insns'],['-O2','-fno-exceptions','-funroll-loops'],['-O2','-fno-exceptions','-fno-strict-aliasing','-fno-tree-dominator-opts']):
    flags(fl); r=sweep(a,[(str(fl),T)],1)
