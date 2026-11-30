# Run: python3 tools/excavator_ik.py — prints the boom, stick and bucket angles used by the
# m-dig-* keyframes in css/style.css. Edit the poses list to change the dig cycle.
# Joint angles for the excavator's dig cycle, from where the wrist (bucket pin) and bucket need to be.
import math
S=(112,84); E0=(160,30); W0=(212,72)
L1=math.dist(S,E0); L2=math.dist(E0,W0)
boom0=math.degrees(math.atan2(E0[1]-S[1],E0[0]-S[0])); stick0=math.degrees(math.atan2(W0[1]-E0[1],W0[0]-E0[0]))
T=(-6,44)  # bucket teeth relative to the wrist when unrotated
def rot(p,a):
    r=math.radians(a); return (p[0]*math.cos(r)-p[1]*math.sin(r), p[0]*math.sin(r)+p[1]*math.cos(r))
def wrist_for_teeth(t,phi):
    v=rot(T,phi); return (t[0]-v[0], t[1]-v[1])
def ik(W):
    d=math.dist(S,W); assert d<L1+L2-1, (W,d)
    b=math.degrees(math.atan2(W[1]-S[1],W[0]-S[0]))
    a=math.degrees(math.acos((L1*L1+d*d-L2*L2)/(2*L1*d)))
    boom=b-a
    E=(S[0]+L1*math.cos(math.radians(boom)), S[1]+L1*math.sin(math.radians(boom)))
    stick=math.degrees(math.atan2(W[1]-E[1],W[0]-E[0]))
    return boom-boom0, (stick-stick0)-(boom-boom0), E
poses=[ # (percent, wrist or teeth, bucket angle: 0 = opening faces the cab, +90 = curled closed, negative = open/dumping)
 (0,  ('w',(204,52)), -40),
 (16, ('t',(212,141)), -15),   # reach out, teeth into the ground
 (22, ('t',(206,144)), -5),
 (40, ('t',(176,143)), 45),    # drag back toward the machine through the soil
 (50, ('w',(204,98)), 100),    # curl closed, full
 (62, ('w',(198,50)), 100),    # lift
 (76, ('w',(214,60)), -60),    # out over the spoil pile, open to dump
 (86, ('w',(214,60)), -60),
 (100,('w',(204,52)), -40),
]
for pc,(k,p),phi in poses:
    W = p if k=='w' else wrist_for_teeth(p,phi)
    tb,ts,E=ik(W)
    tk=phi-(tb+ts)
    teeth=(W[0]+rot(T,phi)[0], W[1]+rot(T,phi)[1])
    print(f"{pc:3}%  boom {tb:7.1f}  stick {ts:7.1f}  bucket {tk:7.1f}   wrist ({W[0]:.0f},{W[1]:.0f}) teeth ({teeth[0]:.0f},{teeth[1]:.0f})")
