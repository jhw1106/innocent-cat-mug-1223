#!/usr/bin/env python3
"""Never Anywhere Near It.

Draws one original 1024x1024 picture of a house cat sitting calmly
beside a freshly knocked-over coffee mug, acting completely
innocent (pure PIL, no external assets), to /output/entry.png.
"""
import math, os
from PIL import Image, ImageDraw

S=2; W=1024*S
INK=(52,38,34)
ORANGE=(240,158,72); ORANGE_D=(205,116,44); CREAM=(255,244,226)
PINK=(250,160,165); COFFEE=(122,76,42); COFFEE_L=(168,114,68)
def sc(v): return v*S
def box(a,b,c,d): return [sc(a),sc(b),sc(c),sc(d)]
def ellipse(d,b,fill,outline=None,width=5):
    d.ellipse(box(*b),fill=fill,outline=outline,width=sc(width) if outline else 1)
def circle(d,cx,cy,r,fill,outline=None,width=5):
    ellipse(d,(cx-r,cy-r,cx+r,cy+r),fill,outline,width)
def line(d,pts,fill,width=6):
    d.line([(sc(x),sc(y)) for x,y in pts],fill=fill,width=sc(width),joint="curve")
def poly(d,pts,fill,outline=None,width=5):
    p=[(sc(x),sc(y)) for x,y in pts]; d.polygon(p,fill=fill)
    if outline: d.line(p+[p[0]],fill=outline,width=sc(width),joint="curve")
def rrect(d,b,r,fill,outline=None,width=5):
    d.rounded_rectangle(box(*b),radius=sc(r),fill=fill,outline=outline,width=sc(width) if outline else 1)
def arc(d,b,s,e,fill,width=6):
    d.arc(box(*b),s,e,fill=fill,width=sc(width))

def paw_print(d,cx,cy,scale,ang,color):
    # main pad + toes, rotated roughly by ang (deg)
    a=math.radians(ang)
    def rot(x,y):
        return (cx+x*math.cos(a)-y*math.sin(a), cy+x*math.sin(a)+y*math.cos(a))
    x,y=rot(0,8*scale); ellipse(d,(x-17*scale,y-13*scale,x+17*scale,y+13*scale),color)
    for dx,dy in [(-22,-8),(-8,-18),(8,-18),(22,-8)]:
        x,y=rot(dx*scale,dy*scale); circle(d,x,y,7.5*scale,color)

def draw():
    img=Image.new("RGB",(W,W),(250,232,205))
    d=ImageDraw.Draw(img,"RGBA")
    # wall gradient
    for y in range(0,720,4):
        t=y/720; c=(int(252-14*t),int(236-22*t),int(210-34*t))
        d.rectangle(box(0,y,1024,y+4),fill=c)
    # window with daylight, upper right
    rrect(d,(688,64,968,372),18,(190,226,245),INK,7)
    line(d,[(828,64),(828,372)],INK,7); line(d,[(688,218),(968,218)],INK,7)
    circle(d,762,140,34,(255,220,110))
    for cx,cy in [(770,300),(905,150)]:
        ellipse(d,(cx-52,cy-20,cx+52,cy+20),(255,255,255,220))
        ellipse(d,(cx-30,cy-34,cx+34,cy+14),(255,255,255,220))
    # picture frame, upper left: fish portrait (motive?)
    rrect(d,(64,76,300,300),10,(255,250,238),INK,7)
    poly(d,[(205,190),(262,142),(262,238)],(110,180,220),INK,5)
    ellipse(d,(98,142,228,238),(140,200,235),INK,5)
    circle(d,140,178,8,INK)
    arc(d,(150,160,205,220),300,60,INK,4)
    # hanging plant top center
    line(d,[(480,0),(480,70)],INK,5)
    poly(d,[(430,70),(530,70),(508,140),(452,140)],(200,110,80),INK,6)
    for ang in range(-75,80,25):
        a=math.radians(ang-90)
        x2,y2=480+math.cos(a)*88,92+math.sin(a)*80
        line(d,[(480,92),(x2,y2)],(80,160,95),8)
        circle(d,x2,y2,24,(105,190,115),INK,3)
    # table
    d.rectangle(box(0,716,1024,1024),fill=(176,118,74))
    d.rectangle(box(0,716,1024,748),fill=(196,138,88))
    line(d,[(0,716),(1024,716)],INK,7)
    for y in (800,884,968):
        line(d,[(0,y),(1024,y+8)],(150,98,58),5)
    # soft shadows
    ellipse(d,(150,862,600,930),(120,75,40,90))
    ellipse(d,(600,820,985,900),(120,75,40,70))
    # ---- coffee spill (before mug/cat paws) ----
    poly(d,[(600,850),(720,805),(900,812),(975,862),(920,918),(740,935),(610,905),(575,875)],COFFEE)
    poly(d,[(650,852),(800,828),(905,848),(880,895),(720,905),(640,882)],COFFEE_L)
    for (x,y,r) in [(612,812,13),(985,800,11),(950,930,14),(660,940,10),(1010,880,9),(600,905,8)]:
        circle(d,x,y,r,COFFEE)
    # splash arcs near mug mouth
    for (x,y,r) in [(648,770,9),(622,735,7),(675,728,6)]:
        circle(d,x,y,r,COFFEE)
    # paw prints in coffee leading from spill to the cat
    paw_print(d,600,905,1.25,-65,(66,38,20))
    paw_print(d,512,945,1.25,-100,(66,38,20,235))
    paw_print(d,420,928,1.15,-85,(80,48,26,200))
    # ---- tipped mug on its side, mouth toward cat ----
    # handle peeking up behind the body
    arc(d,(782,650,884,792),180,360,INK,30)
    arc(d,(782,650,884,792),180,360,(84,150,200),18)
    # body (rotated look: horizontal cylinder)
    rrect(d,(700,712,905,838),34,(84,150,200),INK,7)
    ellipse(d,(668,712,748,838),(240,248,252),INK,7)      # mouth rim
    ellipse(d,(688,734,730,816),COFFEE,INK,4)             # coffee inside rim
    ellipse(d,(872,724,918,826),(64,124,172),INK,6)       # base
    # mug decoration: sun
    circle(d,812,775,26,(255,214,90),INK,4)
    for ang in range(0,360,45):
        a=math.radians(ang)
        line(d,[(812+math.cos(a)*32,775+math.sin(a)*32),(812+math.cos(a)*44,775+math.sin(a)*44)],(255,214,90),7)
    # drip from rim
    line(d,[(700,838),(700,872)],COFFEE,10); circle(d,700,880,9,COFFEE)
    # ---- cat, sitting upright, center-left ----
    # tail curled around front, tip near spill (evidence)
    pts=[]
    for i in range(41):
        t=i/40; ang=math.radians(200-215*t)
        pts.append((375+math.cos(ang)*235, 800+math.sin(ang)*88))
    line(d,pts,ORANGE,52)
    line(d,pts[-6:],CREAM,52)
    for i in range(6,38,8):
        x,y=pts[i]; line(d,[(x-8,y-22),(x+8,y+22)],ORANGE_D,10)
    # body
    ellipse(d,(205,470,560,905),ORANGE,INK,7)
    ellipse(d,(290,580,478,890),CREAM)  # belly
    # body stripes
    for (x,y) in [(262,560),(252,645),(500,560),(512,645)]:
        line(d,[(x-22,y),(x+22,y+12)],ORANGE_D,12)
    # front legs straight down, paws together (too neat)
    for x in (330,428):
        rrect(d,(x-40,690,x+40,884),36,ORANGE,INK,6)
        ellipse(d,(x-46,846,x+46,902),CREAM,INK,6)
        for i in (-1,0,1):
            line(d,[(x+i*20,862),(x+i*20,886)],INK,4)
    # one front paw is coffee-stained (the smoking gun)
    ellipse(d,(386,852,474,902),(150,100,60,190))
    circle(d,455,898,8,COFFEE)  # drip off paw
    # haunches
    ellipse(d,(178,740,320,905),ORANGE,INK,6)
    ellipse(d,(448,740,590,905),ORANGE,INK,6)
    ellipse(d,(205,850,330,912),CREAM,INK,6)
    ellipse(d,(440,850,565,912),CREAM,INK,6)
    # ears
    poly(d,[(258,330),(238,150),(392,248)],ORANGE,INK,7)
    poly(d,[(272,300),(264,192),(358,252)],PINK)
    poly(d,[(512,330),(532,150),(378,248)],ORANGE,INK,7)
    poly(d,[(498,300),(506,192),(412,252)],PINK)
    # head
    ellipse(d,(222,215,548,545),ORANGE,INK,7)
    # forehead stripes
    for x in (340,385,430):
        line(d,[(x,238),(x,292)],ORANGE_D,13)
    for (x,y,dx) in [(262,380,-1),(508,380,1)]:
        line(d,[(x,y),(x+dx*30,y+14)],ORANGE_D,11)
    # muzzle
    ellipse(d,(305,405,465,530),CREAM)
    # huge innocent eyes looking up-left, away from mug
    for cx in (322,448):
        ellipse(d,(cx-42,318,cx+42,428),(255,255,255),INK,5)
        circle(d,cx-13,352,27,(70,140,90),INK,4)
        circle(d,cx-15,350,14,(30,26,26))
        circle(d,cx-24,338,8,(255,255,255))
        circle(d,cx-4,364,4,(255,255,255))
    # raised brows = innocence performance
    arc(d,(272,282,372,340),195,335,INK,7)
    arc(d,(398,282,498,340),205,345,INK,7)
    # nose + tiny 'who, me?' mouth
    poly(d,[(368,438),(402,438),(385,462)],PINK,INK,4)
    arc(d,(352,452,386,486),20,160,INK,5)
    arc(d,(384,452,418,486),20,160,INK,5)
    # blush + whiskers (one whisker has a coffee drop)
    ellipse(d,(248,425,318,462),(250,160,145,160))
    ellipse(d,(452,425,522,462),(250,160,145,160))
    for (x1,y1,x2,y2) in [(300,450,185,428),(302,472,192,478),(470,450,585,428),(468,472,578,478)]:
        line(d,[(x1,y1),(x2,y2)],(120,95,80),4)
    circle(d,582,430,8,COFFEE)
    # collar with bell (bell suspiciously still)
    arc(d,(300,500,470,600),25,155,(200,70,80),22)
    circle(d,385,578,24,(255,205,80),INK,5)
    line(d,[(368,586),(402,586)],INK,4); circle(d,385,596,5,INK)
    # one nervous sweat drop by the ear, plus wet shine streaks
    # on the spill so the coffee reads as freshly spilled liquid
    poly(d,[(565,300),(545,345),(585,345)],(140,200,240),INK,4)
    circle(d,565,345,20,(140,200,240),INK,4)
    circle(d,558,338,6,(255,255,255,220))
    for (x1,y1,x2,y2) in [(680,862,790,845),(820,885,910,872),(700,900,775,912)]:
        line(d,[(x1,y1),(x2,y2)],(255,230,200,150),7)
    return img.resize((1024,1024),Image.LANCZOS)

def main():
    os.makedirs("/output",exist_ok=True)
    draw().save("/output/entry.png")

if __name__=="__main__":
    main()
