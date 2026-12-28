"""chain.py SECS K/N MIN MAX: runs nmb, clt, vwt, crf over the open near misses (score MIN..MAX, open.txt order) repeatedly while one of them improves"""
import os,sys,re,time,io,contextlib; S=os.environ['S']; sys.path.insert(0,S)
import nmb,clt,vwt,crf
