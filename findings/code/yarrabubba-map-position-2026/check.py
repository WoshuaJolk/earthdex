#!/usr/bin/env python3
"""A portable independent check using the public catalogue and geological reference points.
All longitudes and latitudes here describe the already confirmed Yarrabubba impact.
"""
from math import radians,sin,cos,tan,atan,atan2,sqrt,hypot
from itertools import product
def separation(p,q):
 # Vincenty inverse on WGS84, metres. Intended for these nearby positions only.
 a=6378137.;f=1/298.257223563;b=a*(1-f)
 U,V=[atan((1-f)*tan(radians(t[1]))) for t in [p,q]]
 L=radians(q[0]-p[0]);lam=L
 for _ in range(50):
  s=hypot(cos(V)*sin(lam),cos(U)*sin(V)-sin(U)*cos(V)*cos(lam))
  if s==0:return 0.
  c=sin(U)*sin(V)+cos(U)*cos(V)*cos(lam)
  sigma=atan2(s,c)
  h=cos(U)*cos(V)*sin(lam)/s
  k=1-h*h
  m=c-2*sin(U)*sin(V)/k if k>1.e-16 else 0.
  C=f/16*k*(4+f*(4-3*k))
  u=L+(1-C)*f*h*(sigma+C*s*(m+C*c*(2*m*m-1)))
  if abs(u-lam)<1.e-14:break
  lam=u
 else:raise ValueError('Geodesic failed to converge')
 t=k*(a*a-b*b)/(b*b)
 A=1+t/16384*(4096+t*(-768+t*(320-175*t)))
 B=t/1024*(256+t*(-128+t*(74-47*t)))
 adj=B*s*(m+B/4*(c*(2*m*m-1)-B/6*m*(4*s*s-3)*(4*m*m-3)))
 return b*A*(sigma-adj)

# Coordinate pairs are (east longitude, north latitude). All three are public.
# Western University, Impact Earth, record 185. Field as shown on 29 Dec 2026.
# https://impact.uwo.ca/impact-craters/map/?crater_id=185
display = (119 + 49/60 + 60/3600, -(27 + 10/60))
pin = (119.833333, -27.166667)  # Six-decimal map export for the same record.

# Erickson et al., 2020, Barlangi Rock near Fig. 1.
# https://doi.org/10.1038/s41467-019-13985-7
rock = (118 + 50/60, -(27 + 10/60))

# Geoscience Australia, Australian Asteroid Impacts GIS 2016, dataset 101246.
# https://pid.geoscience.gov.au/dataset/ga/101246 (CC BY 4.0).
# Treat GDA94 as WGS84 for this kilometre-scale check.
inventory = (118.8345, -27.1823)


def radius(p):
    """Largest distance to a corner of a half-minute rounding box, metres."""
    return max(separation(p, (p[0]+i/120, p[1]+j/120))
               for i,j in product((-1,1), repeat=2))


def run():
    if separation(display, pin) > 0.10:
        raise ValueError('Display does not agree with export')
    for label, (x, y) in [('Map display normalized', display), ('Proposed reference', rock)]:
        print(f'{label}: {int(x)} deg {round((x-int(x))*60)} min E, '
              f'{int(abs(y))} deg {round((abs(y)-int(abs(y)))*60)} min S')
    for label, xy in [('Map export', pin), ('Barlangi Rock', rock),
                      ('GA inventory', inventory)]:
        print(f'{label}: latitude {xy[1]:.6f}, longitude {xy[0]:.6f}')
    distance = separation(pin, rock)
    delta = display[0] - rock[0]
    print(f'Eastward discrepancy: {delta:.2f} degree')
    print(f'Map to rock: {distance/1000:.2f} km')
    print(f'Inventory to rock: {separation(inventory, rock)/1000:.2f} km')
    print(f'Map to inventory: {separation(pin, inventory)/1000:.2f} km')
    print(f'Display versus export: {separation(display, pin):.2f} m')
    print(f'Rounding radius at rock: {radius(rock):.1f} m')
    print(f'Rounded up to 10 m for the reference point: {int(radius(rock)//10+1)*10} m')
    floor = (distance - radius(pin) - radius(rock)) / 1000
    print(f'Separation after allowing half a minute per axis at both ends: {floor:.2f} km')
    if abs(delta-1) > 1.e-7 or floor < 96.6 or separation(inventory, rock) > 1800:
        raise ValueError('Recheck the input coordinates')


if __name__ == '__main__':
    run()
