# Fit phone pose (pinhole camera) to measured silhouette points of the reference.
import numpy as np, sys
W,H=7.06,14.66
def R(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=np.cos(rx),np.sin(rx),np.cos(ry),np.sin(ry),np.cos(rz),np.sin(rz)
    Rx=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]);Ry=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]);Rz=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
    return Rz@Ry@Rx
def proj(p,f,pts):  # p=[x,y,z,rx,ry,rz]; camera at origin looking -z, y up; image y down
    P=(R(*p[3:6])@pts.T).T+p[:3]
    return np.stack([540+f*P[:,0]/(-P[:,2]), 960-f*P[:,1]/(-P[:,2])],1)
def model(params,sets):
    f=params[0];out=[]
    for i,(pts,obs) in enumerate(sets):
        out.append((proj(params[1+6*i:7+6*i],f,pts)-obs).ravel())
    return np.concatenate(out)
corner=lambda u,v:[u*W/2,v*H/2,0]
# frame 66.7: four corners ; frame 73.8: TL,TR + edge points at y=1700 (u=-1/+1, v unknown -> use approx v=-0.75)
s1=(np.array([corner(-1,1),corner(1,1),corner(1,-1),corner(-1,-1)]),np.array([[262,627],[792,574],[848,1862],[262,1820]],float))
s2=(np.array([corner(-1,1),corner(1,1),corner(1,-0.62),corner(-1,-0.62)]),np.array([[227,600],[936,564],[978,1700],[245,1700]],float))
sets=[s1,s2]
x=np.array([1500, 0,-1,-30,0.1,-0.2,-0.05, 0,-1,-28,0.1,-0.2,-0.04])
lam=1e-2
for it in range(400):
    r=model(x,sets);J=np.zeros((len(r),len(x)))
    for k in range(len(x)):
        d=np.zeros_like(x);d[k]=1e-5*max(1,abs(x[k]));J[:,k]=(model(x+d,sets)-r)/d[k]
    A=J.T@J+lam*np.diag(np.diag(J.T@J)+1e-9);dx=-np.linalg.solve(A,J.T@r)
    if (model(x+dx,sets)**2).sum()<(r**2).sum(): x=x+dx;lam*=0.5
    else: lam*=4
r=model(x,sets);print('rms',np.sqrt((r**2).mean()))
print('f_px',x[0],'lens(mm, 36mm sensor over 1080px)',x[0]*36/1080)
for i in range(2):
    p=x[1+6*i:7+6*i];print('pos',p[:3].round(2),'rot deg',np.degrees(p[3:6]).round(2))
