"""Build assets/geo/sat/newyear.png: when each place reaches midnight on 1 January 2027 (value = quarter hours after UTC+14, plus 4).
usage: python3 engine_atlas/build_newyear.py <out.png>   needs timezonefinder and tzdata (pip install --target engine_atlas/tzlib)
The committed file is also cut to land (countries without Antarctica, 5120 px wide), sea = 255.
lights.jpg in the same folder is NASA Black Marble 2016 (GIBS layer VIIRS_Black_Marble), Mercator, +-82 degrees.
"""
import sys,os,time
sys.path.append(os.path.dirname(os.path.abspath(__file__))+'/tzlib')
import numpy as np
from datetime import datetime as D,timezone as T
from zoneinfo import ZoneInfo
from multiprocessing import Pool
from timezonefinder import TimezoneFinder
W=2560;Y=float(np.log(np.tan(np.pi/4+np.radians(82)/2)));H=round(W*Y/np.pi)
t=D(2027,1,1,tzinfo=T.utc);cache={}
def off(z):
    z={'Asia/Urumqi':'Asia/Shanghai'}.get(z,z)   # official time: all of China uses UTC+8
    if z not in cache: cache[z]=t.astimezone(ZoneInfo(z)).utcoffset().total_seconds()/3600
    return cache[z]
def row(j):
    global f
    if 'f' not in globals(): f=TimezoneFinder()
    y=Y-(j+.5)*2*Y/H; la=float(np.degrees(2*np.arctan(np.exp(y))-np.pi/2)); o=np.zeros(W,np.uint8)
    for i in range(W):
        z=f.timezone_at(lng=(i+.5)/W*360-180,lat=la)
        o[i]=255 if z is None else round((14-off(z))*4)+4
    return o
if __name__=='__main__':
    t0=time.time()
    with Pool(4) as p: A=np.stack(p.map(row,range(H),chunksize=16))
    from PIL import Image; Image.fromarray(A).save(sys.argv[1]); u,c=np.unique(A,return_counts=True); print(A.shape,time.time()-t0,dict(zip(((60-u.astype(float))/4).tolist(),c.tolist())))
