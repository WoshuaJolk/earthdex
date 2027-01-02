"""Optional, long: would other days and other pack ice look as ringed?

  python other_ice.py FOLDER                       everything, June to September 2024: 4 GB and about 25 minutes on 4 processors
  python other_ice.py FOLDER 0718 0801 storm       the storm's own place only: 15 files, 0.5 GB, a few minutes

A window is what two days changed: the mean of 4 half-day maps minus the mean of 4 maps centred 5 days earlier, with everything
wider than 300 km taken away. Its score is the share of the pattern explained by distance from a middle alone, for the best middle
within 300 km. Files come from NOAA, two at a time."""
import csv, datetime as D, os, subprocess, sys, warnings
from multiprocessing import Pool
import numpy as np, xarray as xr
from global_land_mask import globe
from pyproj import Transformer
from scipy.ndimage import binary_dilation, gaussian_filter, map_coordinates
warnings.filterwarnings("ignore")
if len(sys.argv) < 2: sys.exit(__doc__)
C=os.path.abspath(sys.argv[1]); os.makedirs(C,exist_ok=True)
def laea(lat0=-64.,lon0=-14.):
    p=f"+proj=laea +lat_0={lat0} +lon_0={lon0} +ellps=WGS84 +units=km"
    return Transformer.from_crs(4326,p,always_xy=True)
STEP=12.5; N=161; ax=(np.arange(N)-80)*STEP
X,Y=np.meshgrid(ax,ax)   # row 0 = south
def grid_ll(T): return T.transform(X,Y,direction='INVERSE')
def ssmis(day,pas,T=None,chans=('91h','91v','37h','37v','19h','19v','150h','22v')):
    """one day's ascending or descending map on our grid, with the hour of each cell"""
    T=T or laea(); lon,lat=grid_ll(T)
    d=xr.open_dataset(f'{C}/CSU_SSMIS_FCDR-GRID_V02R00_F18_D2024{day}.nc')
    r=(lat+89.875)/.25; c=((lon%360)-.125)/.25
    o={}
    for k in chans:
        a=d[f'fcdr_tb{k}_{pas}'].values
        a=np.concatenate([a,a[:,:4]],1)
        o[k]=map_coordinates(a,[r,c],order=1,mode='nearest')
    t=d[f'time_offset_{pas}'].values
    o['hour']=map_coordinates(np.concatenate([t,t[:,:4]],1),[r,c],order=0,mode='nearest')
    return o
def smooth(a,km):
    s=km/STEP; w=np.isfinite(a)
    n=gaussian_filter(np.where(w,a,0),s); q=gaussian_filter(w.astype(float),s)
    with np.errstate(all='ignore'): return np.where(w&(q>.35),n/q,np.nan)
def highpass(a,km=300): return a-smooth(a,km/2.355)
def ice(o): # ice: 19H high and 19V-19H small (open water is cold and strongly polarised)
    return (o['19v']-o['19h']<45)&(o['19v']>215)
R=np.hypot(X,Y)
B='https://www.ncei.noaa.gov/data/ssmis-brightness-temperature-csu/access/FCDR-GRID/2024/'
K=('PD91','91H','PD37','37H')
c=np.arange(-300,301,25); CEN=[(a,b) for a in c for b in c if a*a+b*b<=90000]
IDX=[]
for cx,cy in CEN:
    r=np.hypot(X-cx,Y-cy); m=np.flatnonzero((r>=75)&(r<450)); th=(np.degrees(np.arctan2(Y-cy,X-cx))%360//15).astype(int)
    IDX.append((m,((r.flat[m]-75)//25).astype(int),th.flat[m]))
FULL=[np.bincount(t,minlength=24) for _,_,t in IDX]
def fast(a):
    f=a.ravel(); g=np.isfinite(f)
    near=f[(R.ravel()<750)&g]
    if len(near)<4000: return None
    f=np.clip(f,*np.percentile(near,[1,99])); best=None
    for (m,b,t),full,(cx,cy) in zip(IDX,FULL,CEN):
        k=g[m]
        if k.mean()<.7 or (np.bincount(t[k],minlength=24)>.6*full).sum()<18: continue
        v=f[m][k]; bb=b[k]; n=np.bincount(bb); mu=np.bincount(bb,v)/np.maximum(n,1)
        s=1-((v-mu[bb])**2).sum()/((v-v.mean())**2).sum()
        if best is None or s>best[0]: best=(round(float(s),3),int(cx),int(cy),round(float(np.ptp(mu)),1))
    return best
def patch(pt):
    la,lo,d0,d1=pt; T=laea(la,lo); lon,lat=grid_ll(T)
    land=binary_dilation(globe.is_land(np.clip(lat,-89.9,89.9),(lon+180)%360-180),iterations=3)
    P={}; out=[]; d=d0
    days=[d0+D.timedelta(i) for i in range((d1-d0).days+1)]
    def load(day):
        if day in P: return P[day]
        q=[]
        for p in('dsc','asc'):
            try: o=ssmis(day.strftime('%m%d'),p,T,('91h','91v','37h','37v','19h','19v'))
            except Exception: q.append(None); continue
            k=ice(o)&~land
            q.append({n:np.where(k,v,np.nan).astype('f4') for n,v in(('PD91',o['91v']-o['91h']),('91H',o['91h']),('PD37',o['37v']-o['37h']),('37H',o['37h']))})
        P[day]=q; return q
    for d in days[5:-1]:
        for z in [k for k in P if (d-k).days>5]: del P[z]
        A=[x for e in(0,1) for x in load(d+D.timedelta(e)) if x]; Z=[x for e in(-5,-4) for x in load(d+D.timedelta(e)) if x]
        if len(A)<3 or len(Z)<3: continue
        row=[]
        for n in K:
            with np.errstate(all='ignore'):
                ch=np.nanmean([x[n] for x in A],0)-np.nanmean([x[n] for x in Z],0)
            row.append(fast(highpass(ch,300)))
        if any(row): out.append((la,lo,d.strftime('%m%d'),row))
    return out
if __name__=='__main__':
    a,b=(sys.argv[2:4] if len(sys.argv)>3 else ('0601','0930'))
    d0,d1=[D.datetime.strptime('2024'+s,'%Y%m%d') for s in(a,b)]
    L=[f"CSU_SSMIS_FCDR-GRID_V02R00_F18_D{(d0+D.timedelta(i)):%Y%m%d}.nc" for i in range((d1-d0).days+1)]
    todo=[B+f for f in L if not os.path.exists(f'{C}/{f}')]
    subprocess.run(['xargs','-n1','-P2','curl','-sf','-m','600','--retry','2','--retry-delay','10','-O'],input='\n'.join(todo),text=True,cwd=C)
    print('files',sum(os.path.exists(f'{C}/{f}') for f in L),'of',len(L),flush=True)
    pts=[(-64.,-14.,d0,d1)]
    for la in(-61,-64.5,-68,-71.5,-75):
        n=int(40000*np.cos(np.radians(la))/700)
        pts+=[(float(la),round(-180+360*i/n,1),d0,d1) for i in range(n)]
    if 'storm' in sys.argv: pts=pts[:1]
    F=open(f'{C}/other_ice.csv','w',newline=''); w=csv.writer(F); w.writerow(['lat','lon','first_day']+[f'{k}_{x}' for k in K for x in('score','cx_km','cy_km','ring_range_K')])
    with Pool(int(os.environ.get('NP',os.cpu_count()))) as p:
        for i,o in enumerate(p.imap(patch,pts)):
            for la,lo,d,row in o: w.writerow([la,lo,d]+[v for r in row for v in(r or ('',)*4)])
    F.close()
    R_=list(csv.DictReader(open(f'{C}/other_ice.csv')))
    for k in K:
        f=lambda r: float(r[k+'_score'] or 'nan')
        own={r['first_day']:f(r) for r in R_ if r['lat']=='-64.0' and r['lon']=='-14.0'}; e=own.get('0725',np.nan)
        same=np.array([v for d,v in own.items() if not '0720'<=d<='0802'])
        oth=np.array([f(r) for r in R_ if not('0719'<=r['first_day']<='0802' and -68<=float(r['lat'])<=-60 and -32<=float(r['lon'])<=4)])
        same,oth=same[np.isfinite(same)],oth[np.isfinite(oth)]
        print(f"{k}: storm, 25-26 July {e:.3f} | same place, other days: {(same>=e).sum()} of {len(same)} score as high | other ice: {(oth>=e).sum()} of {len(oth)}")
