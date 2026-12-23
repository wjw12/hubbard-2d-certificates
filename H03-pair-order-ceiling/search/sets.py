from grid import *
from stability import Kset
T_=dict(EEs=((1,1),),TEs=((1,1),),ED0s=((1,1),),ED1s=((1,1),)); c_=dict(cccs=((0,3),(1,3),(2,1)))
Y=dict(R1=4,Ecs=((0,3),(1,2),(2,3),(3,2)),R2=2,**c_,**T_); LAM=str(Fr(24,10)*Fr(28284271,10**7))
M=dict(R1=4,Ecs=((0,3),(1,3),(2,2)),R2=2,**c_,**T_)
