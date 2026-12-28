#!/usr/bin/env python3
"""Tiny flour-dusted robot proudly presenting a hilariously lopsided sourdough.
Procedural PIL render at 3x, downscaled to 1024x1024. Pure-stdlib PNG fallback."""
import math, os, random, struct, zlib

W = H = 1024
S = 3  # supersample

def out_path():
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---------- PIL path ----------
def render_pil(path):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    random.seed(7)
    w, h = W*S, H*S
    img = Image.new("RGB", (w, h), (255, 243, 214))
    d = ImageDraw.Draw(img, "RGBA")
    def X(v): return v*S
    def box(x0,y0,x1,y1): return [X(x0),X(y0),X(x1),X(y1)]
    def ell(x0,y0,x1,y1,**k): d.ellipse(box(x0,y0,x1,y1), **k)
    def rrect(x0,y0,x1,y1,r,**k): d.rounded_rectangle(box(x0,y0,x1,y1), radius=X(r), **k)
    def poly(pts,**k): d.polygon([(X(x),X(y)) for x,y in pts], **k)
    def line(pts,width,**k): d.line([(X(x),X(y)) for x,y in pts], width=int(X(width)), joint="curve", **k)
    def arc(x0,y0,x1,y1,a0,a1,width,**k): d.arc(box(x0,y0,x1,y1), a0, a1, width=int(X(width)), **k)

    INK=(74,48,38,255); CREAM=(255,243,214,255)
    # wall: warm gradient bands + big arch window glow behind hero
    for i in range(64):
        t=i/63; c=(int(255-18*t),int(243-38*t),int(214-52*t),255)
        d.rectangle([0,h*i//64,w,h*(i+1)//64+1], fill=c)
    # arch
    d.rounded_rectangle(box(150,60,874,900), radius=X(360), fill=(168,216,205,255))
    d.rounded_rectangle(box(178,88,846,900), radius=X(334), fill=(196,232,218,255))
    # sun rays / window panes subtle
    for ang in range(-60,61,30):
        x2=512+430*math.sin(math.radians(ang)); y2=470-430*math.cos(math.radians(ang))
        line([(512,470),(x2,y2)],5,fill=(255,255,255,70))
    ell(392,150,632,390,fill=(255,236,170,120))
    # bunting
    cols=[(232,106,90,255),(244,183,84,255),(94,178,164,255),(240,130,150,255)]
    for i in range(9):
        x=110+i*100; y=58+22*math.sin(i/8*math.pi)
        poly([(x,y),(x+58,y+4),(x+29,y+58)],fill=cols[i%4])
    line([(95,52),(512,96),(930,52)],4,fill=(140,95,70,255))

    # counter
    d.rectangle(box(0,842,1024,1024), fill=(176,116,72,255))
    d.rectangle(box(0,842,1024,872), fill=(205,144,90,255))
    for x in range(0,1024,170):
        line([(x,872),(x-40,1024)],4,fill=(150,94,58,160))
    ell(250,852,790,918,fill=(90,50,30,70))  # shadow

    # flour sack (left, small storytelling)
    poly([(106,842),(122,700),(224,700),(242,842)],fill=(238,220,184,255),outline=INK,width=int(X(6)))
    rrect(114,672,234,716,16,fill=(214,188,146,255),outline=INK,width=int(X(6)))
    ell(128,650,222,692,fill=(255,252,244,255),outline=INK,width=int(X(5)))
    try:
        f1=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(X(27)))
        f2=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(X(64)))
    except Exception:
        f1=f2=ImageFont.load_default()
    d.text((X(174),X(772)),"FLOUR",font=f1,fill=(150,100,64,255),anchor="mm")
    # rolling pin right, resting on counter
    rrect(756,800,944,838,19,fill=(222,170,110,255),outline=INK,width=int(X(5)))
    ell(730,806,762,832,fill=(176,116,72,255),outline=INK,width=int(X(5)))
    ell(938,806,970,832,fill=(176,116,72,255),outline=INK,width=int(X(5)))
    # spilled flour piles + footprints
    for cx,cy,rx in [(300,884,90),(716,892,110),(512,908,150)]:
        ell(cx-rx,cy-18,cx+rx,cy+22,fill=(255,252,244,230))
    for i,(x,y) in enumerate([(352,934),(410,956),(618,950),(672,928)]):
        ell(x-16,y-9,x+16,y+9,fill=(255,252,244,200))

    # ===== LOAF (hero, huge + lopsided) on tray above robot =====
    # steam hearts first (behind loaf top)
    def heart(cx,cy,s,fill):
        ell(cx-s,cy-s*0.7,cx,cy+s*0.25,fill=fill); ell(cx,cy-s*0.7,cx+s,cy+s*0.25,fill=fill)
        poly([(cx-s*0.92,cy),(cx+s*0.92,cy),(cx,cy+s*1.25)],fill=fill)
    heart(330,150,30,(255,255,255,190)); heart(700,128,24,(255,255,255,170)); heart(520,104,20,(255,255,255,150))

    # loaf body: giant left bubble dome, sagging right droop over tray edge
    loaf=[(238,470),(232,392),(272,300),(368,226),(492,206),(590,244),(648,318),
          (700,300),(772,330),(806,420),(792,520),(742,584),(700,540),(660,492),
          (560,470),(400,478),(300,486)]
    # drop shadow shape offset
    poly([(x+10,y+16) for x,y in loaf],fill=(120,70,40,90))
    poly(loaf,fill=(216,138,62,255))
    # smooth with big ellipses
    ell(238,214,660,492,fill=(226,150,70,255))          # main dome
    ell(560,268,812,540,fill=(216,138,62,255))          # right sag bulb
    ell(668,420,806,612,fill=(205,126,54,255))          # drooping ear down
    ell(238,330,470,500,fill=(232,162,84,255))
    # crust shading bottom + highlight top-left (soft, broken up)
    arc(250,226,650,500,15,165,26,fill=(170,96,42,180))
    for cx,cy,rx,ry,a in [(400,300,130,46,110),(350,390,90,34,90),(610,330,86,36,90)]:
        ell(cx-rx,cy-ry,cx+rx,cy+ry,fill=(246,190,110,a))
    # flour dusting on crust (white patches)
    for cx,cy,rx,ry in [(420,300,120,42),(600,340,80,30),(720,430,54,70),(340,410,70,28)]:
        ell(cx-rx,cy-ry,cx+rx,cy+ry,fill=(255,248,230,130))
    # classic sourdough score: one curved leaf slash following the dome, raised ear ridge
    leaf=[(318,404),(372,348),(452,306),(548,288),(596,292),(520,330),(438,372),(362,420)]
    poly(leaf,fill=(255,236,196,255))
    line([(336,404),(420,344),(516,306),(584,296)],7,fill=(190,110,50,255))
    line([(362,420),(438,372),(520,330)],10,fill=(255,248,220,255))
    # one small curved cut on the sagging side
    arc(566,368,664,448,200,320,14,fill=(255,236,196,255))
    arc(566,368,664,448,200,320,5,fill=(190,110,50,255))
    # sag creases where the right side droops over the tray
    arc(640,360,790,540,120,220,7,fill=(170,96,42,200))
    arc(672,420,800,600,110,210,7,fill=(170,96,42,200))
    # a comical extra bubble knob on top
    ell(452,168,566,268,fill=(232,162,84,255),outline=(170,96,42,255),width=int(X(6)))
    ell(478,186,534,228,fill=(252,214,150,220))
    # outline loaf silhouette-ish
    arc(238,214,660,492,180,360,8,fill=INK)
    arc(668,420,806,612,300,150,8,fill=INK)

    # tray
    ell(196,462,828,530,fill=(120,140,150,255),outline=INK,width=int(X(7)))
    ell(222,470,802,518,fill=(178,196,204,255))
    ell(196,462,828,512,fill=(150,170,180,255))

    # ===== ROBOT (tiny, below tray, arms up) =====
    # legs/feet on tiptoe, wobble lines
    line([(452,800),(440,856)],30,fill=(90,120,130,255))
    line([(572,800),(586,856)],30,fill=(90,120,130,255))
    ell(392,846,486,886,fill=(232,106,90,255),outline=INK,width=int(X(6)))
    ell(540,846,634,886,fill=(232,106,90,255),outline=INK,width=int(X(6)))
    for cx in (330,694):
        for r in (34,58):
            arc(cx-r,700-r,cx+r,700+r,200,340 if cx<512 else 200,6,fill=(120,160,155,200))
    # arms raised to tray: warm metal, outside body silhouette, segmented
    for pts in [[(396,656),(318,586),(322,516)],[(628,656),(706,586),(702,516)]]:
        line(pts,46,fill=INK)
        line(pts,36,fill=(244,166,88,255))
        for (x,y) in pts[1:2]:
            ell(x-24,y-24,x+24,y+24,fill=(255,196,120,255),outline=INK,width=int(X(5)))
    # hands gripping tray edge
    ell(292,486,368,548,fill=(255,224,178,255),outline=INK,width=int(X(6)))
    ell(656,486,732,548,fill=(255,224,178,255),outline=INK,width=int(X(6)))
    for x in (312,338,676,702):
        line([(x,500),(x,532)],6,fill=INK)
    # body: rounded mint tin
    rrect(372,600,652,828,86,fill=(126,199,186,255),outline=INK,width=int(X(8)))
    rrect(398,626,626,806,66,fill=(156,218,204,255))
    # apron
    poly([(448,660),(576,660),(606,806),(418,806)],fill=(255,250,238,255),outline=INK,width=int(X(6)))
    line([(448,660),(512,606)],10,fill=(255,250,238,255))
    line([(576,660),(512,606)],10,fill=(255,250,238,255))
    heart(512,724,30,(232,106,90,255))
    rrect(468,762,556,800,12,fill=(255,240,214,255),outline=(200,170,140,255),width=int(X(4)))
    # flour handprint on apron + dust patches on body
    ell(430,700,486,756,fill=(255,255,255,190))
    for dx in (-18,-6,6,18):
        ell(458+dx-7,672,458+dx+7,706,fill=(255,255,255,190))
    for cx,cy,r in [(404,640,26),(624,760,30),(600,632,20)]:
        ell(cx-r,cy-r,cx+r,cy+r,fill=(255,255,255,170))
    # head
    rrect(386,470,638,640,78,fill=(255,224,178,255),outline=INK,width=int(X(8)))
    # ears / bolts
    ell(356,540,402,596,fill=(244,183,84,255),outline=INK,width=int(X(6)))
    ell(622,540,668,596,fill=(244,183,84,255),outline=INK,width=int(X(6)))
    # face screen
    rrect(418,500,606,616,56,fill=(46,62,74,255))
    # eyes looking UP at loaf, huge + shiny, proud
    for cx in (472,552):
        ell(cx-30,516,cx+30,584,fill=(255,255,255,255))
        ell(cx-17,514,cx+17,556,fill=(36,44,54,255))
        ell(cx-6,520,cx+8,536,fill=(255,255,255,255))
    # raised proud brows
    arc(438,500,506,544,200,330,9,fill=(255,220,150,255))
    arc(518,500,586,544,210,340,9,fill=(255,220,150,255))
    # open delighted smile
    d.pieslice(box(478,566,546,622),0,180,fill=(255,150,140,255))
    arc(478,560,546,616,10,170,8,fill=(255,255,255,255))
    # rosy cheeks (on screen edge / head)
    ell(424,572,472,602,fill=(255,150,150,200))
    ell(552,572,600,602,fill=(255,150,150,200))
    # flour dust on head: white cap patch + splodge over one cheek + nose dot
    ell(410,462,560,522,fill=(255,252,244,235))
    ell(548,560,612,624,fill=(255,252,244,170))
    ell(500,548,524,572,fill=(255,252,244,230))
    # chef hat has landed on the loaf's bubble knob, tilted like a trophy crown
    ell(402,128,596,224,fill=(255,252,244,255),outline=INK,width=int(X(7)))
    ell(440,92,560,188,fill=(255,252,244,255),outline=INK,width=int(X(7)))
    poly([(420,196),(584,176),(592,228),(428,248)],fill=(244,238,224,255),outline=INK)
    for x in (462,502,542):
        line([(x,192-(x-420)//8),(x+6,240-(x-420)//8)],5,fill=(214,204,184,255))
    ell(466,108,532,156,fill=(255,255,255,255))
    # flour handprint stamped on the teal body beside the apron (visible white on teal)
    ell(586,690,630,734,fill=(255,255,255,215))
    for dx in (-16,-5,6,17):
        ell(608+dx-6,662,608+dx+6,694,fill=(255,255,255,215))

    # flour cloud puffs around robot + falling specks
    for cx,cy,r in [(292,652,34),(732,662,38),(300,782,26),(762,778,30)]:
        for dx,dy,rr in [(-r,6,r*0.7),(0,-8,r),(r,8,r*0.65)]:
            ell(cx+dx-rr,cy+dy-rr*0.72,cx+dx+rr,cy+dy+rr*0.72,fill=(255,252,244,165))
    for _ in range(90):
        x=random.uniform(180,850); y=random.uniform(180,840); r=random.uniform(3,9)
        ell(x-r,y-r,x+r,y+r,fill=(255,255,255,random.randint(90,200)))
    # sparkles near loaf
    for cx,cy in [(210,300),(830,360),(760,210),(262,180)]:
        poly([(cx,cy-30),(cx+8,cy-8),(cx+30,cy),(cx+8,cy+8),(cx,cy+30),(cx-8,cy+8),(cx-30,cy),(cx-8,cy-8)],
             fill=(255,205,80,255))

    # TA-DA! speech bubble top-right
    rrect(716,84,968,186,44,fill=(255,255,255,255),outline=INK,width=int(X(7)))
    poly([(760,180),(716,238),(812,184)],fill=(255,255,255,255),outline=INK)
    d.text((X(842),X(136)),"TA-DA!",font=f2,fill=(214,84,64,255),anchor="mm")

    img = img.resize((W,H), Image.LANCZOS)
    img.save(path, optimize=True)
    return path

# ---------- stdlib fallback: simplified same scene, raw PNG ----------
def render_fallback(path):
    px = bytearray(W*H*3)
    def setp(x,y,c):
        if 0<=x<W and 0<=y<H:
            i=(y*W+x)*3; px[i:i+3]=bytes(c)
    def shape(fn,c,x0,y0,x1,y1):
        for y in range(max(0,y0),min(H,y1)):
            for x in range(max(0,x0),min(W,x1)):
                if fn(x,y): setp(x,y,c)
    def ell(cx,cy,rx,ry,c):
        shape(lambda x,y: ((x-cx)/rx)**2+((y-cy)/ry)**2<=1,c,cx-rx,cy-ry,cx+rx,cy+ry)
    def rect(x0,y0,x1,y1,c): shape(lambda x,y: True,c,x0,y0,x1,y1)
    rect(0,0,W,H,(196,232,218)); rect(0,842,W,H,(176,116,72))
    ell(450,350,220,145,(226,150,70)); ell(700,430,110,130,(205,126,54))  # lopsided loaf
    ell(512,495,320,34,(150,170,180))  # tray
    rect(386,500,638,640,(255,224,178)); rect(418,510,606,616,(46,62,74))  # head/screen
    ell(472,548,28,34,(255,255,255)); ell(552,548,28,34,(255,255,255))
    ell(472,540,15,20,(36,44,54)); ell(552,540,15,20,(36,44,54))
    rect(372,620,652,828,(126,199,186)); rect(430,660,594,806,(255,250,238))  # body/apron
    ell(440,875,52,20,(232,106,90)); ell(584,875,52,20,(232,106,90))
    for cx,cy,r in [(420,300,60),(300,640,40),(724,650,44),(512,880,140)]:
        ell(cx,cy,r,r//2,(255,252,244))  # flour
    raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(t,data):
        c=struct.pack(">I",len(data))+t+data
        return c+struct.pack(">I",zlib.crc32(t+data)&0xffffffff)
    png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0)) \
        +chunk(b"IDAT",zlib.compress(raw,6))+chunk(b"IEND",b"")
    with open(path,"wb") as f: f.write(png)
    return path

def main():
    path = out_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    try:
        import PIL  # noqa
        render_pil(path)
    except Exception:
        render_fallback(path)
    print(path)

if __name__ == "__main__":
    main()
