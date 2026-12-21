# Fit phone poses to edge scans of the reference (rounded-rect silhouette, pinhole camera, f shared).
import numpy as np, json
W,H,RC=7.06,14.66,1.05
def outline(n=24):
    pts=[]
    for cx,cy,a0 in [(W/2-RC,H/2-RC,0),(-W/2+RC,H/2-RC,90),(-W/2+RC,-H/2+RC,180),(W/2-RC,-H/2+RC,270)]:
        for a in np.radians(np.linspace(a0,a0+90,n)): pts.append([cx+RC*np.cos(a),cy+RC*np.sin(a),0])
    return np.array(pts)
OL=outline()
def R(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=np.cos(rx),np.sin(rx),np.cos(ry),np.sin(ry),np.cos(rz),np.sin(rz)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def proj(p,f):
    P=(R(*p[3:6])@OL.T).T+p[:3]
    return np.stack([540+f*P[:,0]/(-P[:,2]),960-f*P[:,1]/(-P[:,2])],1)
def hits(poly,axis,val):
    out=[];n=len(poly)
    for i in range(n):
        a,b=poly[i],poly[(i+1)%n]
        if (a[axis]-val)*(b[axis]-val)<=0 and a[axis]!=b[axis]:
            t=(val-a[axis])/(b[axis]-a[axis]);out.append(a[1-axis]+t*(b[1-axis]-a[1-axis]))
    return (min(out),max(out)) if out else (np.nan,np.nan)
# measurements: list of (kind, value, target) kind: ('L',y) left x at row y; ('R',y); ('T',x) top y at column x; ('B',x) bottom y
POSES={
 'p667':[('L',840,255),('L',1000,254),('R',840,814),('R',1000,822),('T',400,612),('T',700,580),('B',400,1840)],
 'p671':[('L',840,252),('L',1000,250),('R',840,844),('R',1000,852),('T',400,600),('T',760,564)],
 'p695':[('L',840,248),('L',1000,248),('R',840,916),('R',1000,926),('T',400,606),('T',760,566)],
 'p710':[('L',840,171),('L',1000,168),('R',840,818),('R',1000,833),('T',300,610),('T',760,576)],
 'p725':[('L',840,221),('L',1000,223),('R',840,951),('R',1000,959),('T',400,595),('T',760,563),('L',1770,250),('R',1770,986)],
}
names=list(POSES)
def resid(x):
    f=x[0];r=[]
    for i,k in enumerate(names):
        p=x[1+6*i:7+6*i];poly=proj(p,f)
        for kind,v,tgt in POSES[k]:
            if kind in 'LR': lo,hi=hits(poly,1,v); m=lo if kind=='L' else hi
            else: lo,hi=hits(poly,0,v); m=lo if kind=='T' else hi
            r.append((m-tgt) if np.isfinite(m) else 300)
        r.append(3*(np.degrees(p[3])+6)/6)   # weak prior rx ~ -6 deg
    return np.array(r)
x=[1960]+[0,-3,-23,-0.1,-0.2,0.05]*len(names);x=np.array(x,float)
lam=1e-2
for it in range(300):
    r=resid(x);J=np.zeros((len(r),len(x)))
    for k in range(len(x)):
        d=np.zeros_like(x);d[k]=1e-4*max(1,abs(x[k]));J[:,k]=(resid(x+d)-r)/d[k]
    A=J.T@J+lam*np.diag(np.diag(J.T@J)+1e-6);dx=-np.linalg.solve(A,J.T@r)
    if (resid(x+dx)**2).sum()<(r**2).sum(): x=x+dx;lam=max(lam*0.5,1e-6)
    else: lam*=4
r=resid(x);print('rms',np.sqrt((r**2).mean()).round(2),'f',x[0].round(1))
out={'f_px':x[0]}
for i,k in enumerate(names):
    p=x[1+6*i:7+6*i];out[k]={'pos':p[:3].round(3).tolist(),'rot_deg':np.degrees(p[3:6]).round(2).tolist()};print(k,out[k])
json.dump(out,open('~/reels/clone-skycloud/blocks/E-phone/tools/poses.json','w'),indent=1)
