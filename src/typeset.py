"""Typeset the accompanying English research note with Python 3.10+.
Dependencies: reportlab, matplotlib (STIX), pymupdf, pypdf.
Drawing and layout use points, with distances measured down from the page top.
"""
from pathlib import Path
from functools import lru_cache
from math import sqrt
import re
import hexagon as h

import matplotlib as mpl
from matplotlib.mathtext import MathTextParser
from matplotlib.font_manager import FontProperties
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader
import fitz

ROOT = Path(__file__).resolve().parents[1]
NAME = 'hexagon-partitions'
OUT = ROOT/'output/pdf'/f'{NAME}.pdf'
FONTDIR = Path(mpl.get_data_path())/'fonts/ttf'
for key,fn in [('serif','STIXGeneral.ttf'),('reg','DejaVuSans.ttf'),
               ('bold','DejaVuSans-Bold.ttf'),('num','STIXGeneralBol.ttf')]:
    pm.registerFont(TTFont(key,str(FONTDIR/fn)))
mpl.rcParams['mathtext.fontset']='stix'
parser=MathTextParser('path')
PW,PH=A4
M=51
TW=PW-2*M
ink='#162F40'
body='#162C3B'
dim='#526875'
green='#006F6A'
hot='#B65432'
pale='#E6F3EF'
line='#C3D8D6'
panel='#F3F8F8'
palette=['#ACDCD1','#F7CF9B','#ABCBE3','#ECC1B8']
figures={}
page_number=0
fonts=set()
missing=set()

@lru_cache(None)
def mathplan(expr,size):
    v=parser.parse('$'+expr.strip()+'$',dpi=72,prop=FontProperties(size=size))
    for f,*_ in v.glyphs:
        if f.postscript_name not in fonts:
            pm.registerFont(TTFont('m'+f.postscript_name,f.fname))
            fonts.add(f.postscript_name)
    return v

def label(x,y,s,face='reg',size=10,color=ink,anchor='left'):
    for ch in s:
        if ord(ch) not in pm.getFont(face).face.charWidths:
            missing.add((face,ch))
    c.setFillColor(HexColor(color))
    c.setFont(face,size)
    if anchor=='middle':
        c.drawCentredString(x,PH-y,s)
    elif anchor=='right':
        c.drawRightString(x,PH-y,s)
    else:
        c.drawString(x,PH-y,s)

def rect(x,y,w,ht,color,r=0):
    c.setFillColor(HexColor(color))
    if r:
        c.roundRect(x,PH-y-ht,w,ht,r,stroke=0,fill=1)
    else:
        c.rect(x,PH-y-ht,w,ht,stroke=0,fill=1)

def segment(x1,y1,x2,y2,col=line,lw=.65):
    c.setLineWidth(lw)
    c.setStrokeColor(HexColor(col))
    c.line(x1,PH-y1,x2,PH-y2)

def mathdraw(x,y,v,col=ink):
    c.setFillColor(HexColor(col))
    for f,sz,code,ox,oy in v.glyphs:
        c.setFont('m'+f.postscript_name,sz)
        c.drawString(x+ox,PH-y+oy,chr(code))
    for a,b,w,t in v.rects:
        c.rect(x+a,PH-y+b,w,t,stroke=0,fill=1)

def hexagon(cx,cy,r,n,pcs,sz=11):
    def xy(p):
        a,b=p[:2]
        return cx+(a+b/2)*r/n,cy-sqrt(3)*b*r/(2*n)
    def path(poly):
        q=c.beginPath()
        a,b=xy(poly[0])
        q.moveTo(a,PH-b)
        for pt in poly[1:]:
            a,b=xy(pt)
            q.lineTo(a,PH-b)
        q.close()
        return q
    c.saveState()
    c.setLineJoin(1)
    c.setLineCap(1)
    for poly,col in zip(pcs,palette):
        c.setFillColor(HexColor(col))
        c.drawPath(path(poly),fill=1,stroke=0)
    c.saveState()
    c.clipPath(path(h.board(n)),stroke=0)
    if n<40:
        c.setStrokeAlpha(.46)
        for i in range(1-n,n):
            for a,b in [((i,-n),(i,n)),((-n,i),(n,i)),((-n,n-i),(n,-n-i))]:
                segment(*xy(a),*xy(b),'#FFFFFF',.45)
    c.restoreState()
    c.setLineWidth(1.1)
    c.setStrokeColor(HexColor(ink))
    for poly in pcs:
        c.drawPath(path(poly),stroke=1,fill=0)
        pts=list(map(xy,poly))
        aa=xx=yy=0
        for (a,b),(d,e) in zip(pts,pts[1:]+pts[:1]):
            cross=a*e-b*d
            aa+=cross
            xx+=(a+d)*cross
            yy+=(b+e)*cross
        label(xx/(3*aa),yy/(3*aa)+sz*.32,str(h.area(poly)),'num',sz,ink,'middle')
    c.restoreState()

def render_fig(name,top,ht):
    figures[name]=(page_number-1,(M-.5,top-.5,PW-M+.5,top+ht+.5))
    rect(M,top,TW,ht,panel,8)
    if name=='start':
        a=next(iter(h.three(15)[1].values()))
        b=h.four(15)[1]['pieces']
        for i,(pcs,title) in enumerate([(a,'3 pieces    /    gap 19'),(b,'4 pieces    /    gap 26')]):
            x=M+TW*(i+.5)/2
            hexagon(x,top+ht/2-9,91,15,pcs,13)
            label(x,top+ht-13,title,'bold',10,green,'middle')
    elif name=='ties':
        for i,n in enumerate((8,95)):
            y=top+i*ht/2
            for j,(key,pcs) in enumerate(h.three(n)[1].items()):
                x=M+TW*(j+.5)/2
                hexagon(x,y+ht/4-9,67,n,pcs,11 if n==8 else 9.6)
                desc='T cut    w = '+str(key[2]) if key[0]=='T' else 'parallel    164 / 165'
                label(x,y+ht/2-9,'n = '+str(n)+'      '+desc,'bold',9,green,'middle')
        segment(M+19,top+ht/2,PW-M-19,top+ht/2)
    elif name=='forms':
        for j,(n,title) in enumerate([(12,'Central'),(15,'Two cuts'),(14,'Cap with Y')]):
            x=M+TW*(j+.5)/3
            hexagon(x,top+ht/2-10,66,n,h.four(n)[1]['pieces'],9.6)
            label(x,top+ht-12,f'{title}   /   n = {n}','bold',9.5,green,'middle')
    elif name=='apex':
        n=140
        cx,cy,r=M+98,top+ht/2,74
        d,sol=h.four(n)
        apex=set.intersection(*[set(p) for p in sol['pieces'][1:]])
        assert apex=={(4,-32,28)}
        hexagon(cx,cy,r,n,sol['pieces'],9.5)
        x,y=cx+(4-16)*r/n,cy+16*sqrt(3)*r/n
        c.setStrokeColor(HexColor('#FFFFFF'))
        c.setFillColor(HexColor(hot))
        c.setLineWidth(1)
        c.circle(x,PH-y,3.2,stroke=1,fill=1)
        segment(M+196,top+17,M+196,top+ht-17)
        xx=M+217
        label(xx,top+28,'Side 140    /    cap chord 221','bold',11,green)
        for dy,key,value in [(52,'Cut level','h = 59'),(73,'Junction','(4, -32, 28)'),
                             (94,'Lengths','P = 136,  X = 108'),(122,'Defect','29,552 - 29,241 = 311')]:
            face,col=('bold',hot) if key=='Junction' else ('reg',ink)
            label(xx,top+dy,key,face,10,col)
            label(xx+70,top+dy,value,face,10,col)
    elif name=='phase':
        e=(sqrt(3)-1)/2
        u,v,w=(2-e)/3,(1+2*e)/3,.5+e/6
        a=M+51
        b=TW-73
        for i,(l,r) in enumerate([(w,w),(u,v),(1-v,1-u),(1-w,1-w)]):
            y=top+16+27*i
            label(a-10,y+13,'j = '+str(i),'serif',10,dim,'right')
            rect(a,y,b*l,20,palette[0])
            rect(a+b*r,y,b*(1-r),20,palette[2])
            if r>l:
                rect(a+b*l,y,b*(r-l),20,'#EAA553')
            for t,cnt,tit in [(l/2,2 if i==2 else 1,'x'),((1+r)/2,2 if i==1 else 1,'x + 1')]:
                label(a+t*b,y+13,f'k = {tit}    /    {cnt} '+('orbits' if cnt==2 else 'orbit'),'reg',9.3,ink,'middle')
        for i in range(5):
            label(a+i*b/4,top+136,('%g'%(i/4)),'serif',9,dim,'middle')
        label(a-10,top+136,'t','serif',10,dim,'right')
        rect(a+30,top+150,10,10,'#EAA553')
        label(a+47,top+159,'Parallel chords','reg',9.5,ink)
        label(a+b-25,top+159,'Other bands show T cuts up to board symmetry.','reg',9.5,dim,'right')

inline=re.compile(r'\$([^$]+)\$|\*\*(.+?)\*\*|\[([^\]]+)\]\((https?://[^)]+)\)')
words=re.compile(r"\s+|\S+")
def tokens(txt,sz,caption=False):
    def plain(s,bold=False,url=None):
        for w in words.findall(s):
            if bold:
                face,fs,col='bold',sz*.82,green
            elif caption:
                face,fs,col='reg',sz,dim
            elif url:
                face,fs,col='serif',sz,green
            else:
                face,fs,col='serif',sz,body
            width=pm.stringWidth(w,face,fs)
            yield w,width,face,fs,col,url
    pos=0
    for m in inline.finditer(txt):
        yield from plain(txt[pos:m.start()])
        if m[1]:
            plan=mathplan(m[1],sz)
            yield '#',plan.width+.35,None,plan,ink,None
        elif m[2]:
            yield from plain(m[2],True)
        else:
            yield from plain(m[3],url=m[4])
        pos=m.end()
    yield from plain(txt[pos:])

def wrap(txt,sz,width,caption=False):
    # Word and following punctuation stay together, including after inline math.
    rows=[]
    row=[]
    buf=[]
    used=0.0
    for item in [*tokens(txt,sz,caption),(' ',0,None,None,None,None)]:
        if not item[0].isspace():
            buf.append(item)
            continue
        more=sum(q[1] for q in buf)
        if row and used+more>width:
            rows.append(row[:-1])
            row=[]
            used=0
        if buf:
            row.extend(buf)
            row.append(item)
            used+=more+item[1]
        buf=[]
    if row:
        rows.append(row[:-1])
    return rows

def spans(x,base,row,width,justify):
    total=sum(w[1] for w in row)
    if total>width+.2:
        raise ValueError(('text overflow',page_number,''.join(w[0] for w in row),total,width))
    push=(width-total)/max(1,sum(w[0].isspace() for w in row))
    if not justify or push>2.6:
        push=0
    for s,wx,face,z,col,url in row:
        if face:
            label(x,base,s,face,z,col)
        else:
            mathdraw(x+.15,base,z,col)
        if url:
            c.linkURL(url,(x,PH-base-2,x+wx,PH-base+z),relative=0,thickness=0)
            segment(x,base+2,x+wx,base+2,'#76B5AB',.38)
        x+=wx+(push if s.isspace() else 0)

def page(lines,num,sz,scale,draw=False):
    global page_number
    page_number=num
    lead=sz*scale
    top=72
    head=lines[0].strip('# ')
    cover=num==1
    if draw:
        c.bookmarkPage('sec'+str(num))
        c.addOutlineEntry(head,'sec'+str(num))
        if not cover:
            label(M,39,'How evenly can a hexagon be cut?','bold',9,green)
            section=('Three pieces   /   Orbits' if num<=5 else 'Four pieces   /   Algorithm' if num<=10
                     else 'Four pieces   /   Asymptotics' if num<=15 else 'Unrestricted partitions'
                     if num==16 else 'Checks and sources')
            label(PW-M,39,section,'reg',9,dim,'right')
            segment(M,50,PW-M,50)
            label(M,88,f'{num-1:02d}','num',21,hot)
            label(M+43,88,head.split('. ',1)[1],'bold',18,ink)
        else:
            rect(M,38,24,3,hot)
            label(M+34,43,'DISCRETE GEOMETRY      /      RESEARCH NOTE','bold',9.7,green)
            label(M,92,head,'bold',23.4,ink)
            label(M,121,lines[1],'reg',12.3,green)
            label(M,145,lines[2],'reg',9.3,dim)
        segment(M,PH-49,PW-M,PH-49)
        label(M,PH-30,'Convex partitions on the triangular lattice     /     December 2026','reg',8.6,dim)
        label(PW-M,PH-30,f'{num:02d}    /    18','num',9,green,'right')
    top=162 if cover else 105
    lines=lines[3:] if cover else lines[1:]
    for i,s in enumerate(lines):
        if s.startswith('### '):
            if i:
                top+=lead*.34
            if draw:
                rect(M,top+3.5,2.6,13.5,hot)
                label(M+10,top+15,s[4:],'bold',13,green)
            top+=lead*.5+16
        elif s.startswith('$$'):
            assert s.endswith('$$')
            v=mathplan(s[2:-2],sz*1.148)
            if v.width>TW-4:
                v=mathplan(s[2:-2],sz*1.148*(TW-7)/v.width)
            if draw:
                mathdraw((PW-v.width)/2,top+v.height-v.depth+.22*lead,v,green)
            top+=v.height+.93*lead
        elif s.startswith('!['):
            m=re.fullmatch(r'!\[(.+)\]\(figures/([a-z]+)\.png\)',s)
            cap,name=m[1],m[2]
            ht={'start':204,'ties':300,'forms':154,'phase':175,'apex':146}[name]
            if draw:
                render_fig(name,top,ht)
            top+=ht+8
            captions=wrap(cap,8.4,TW-14,True)
            for row in captions:
                if draw:
                    spans(M+7,top+8,row,TW-14,False)
                top+=14.4
            top+=lead*.45
        elif s.startswith('|'):
            if '---' in s:
                continue
            hdr='Range' in s
            groups=[wrap(t.strip(),sz*.9,wd-15) for t,wd in zip(s.strip('|').split('|'),[129,TW-129])]
            height=max(map(len,groups))*.87*lead+10
            if draw:
                rect(M,top,TW,height,'#CCE7E2' if hdr else panel)
                segment(M,top+height,PW-M,top+height,'#FFFFFF',1.5)
                segment(M+129,top,M+129,top+height,'#FFFFFF',1.5)
                for p,g in enumerate(groups):
                    for j,row in enumerate(g):
                        spans(M+7+129*p,top+5+lead*(.63+j*.87),row,[129,TW-129][p]-15,False)
            top+=height
            if not lines[i+1].startswith('|'):
                top+=.4*lead
        else:
            multi=s.startswith('**')
            ref=num==18 and s.startswith('[')
            size=sz*(.926 if ref else 1)
            dx=12 if multi else 0
            width=TW-2*dx
            rows=wrap(s,size,width)
            heights=[max(lead*(.915 if ref else 1),max([0]+[w[3].height for w in row if not w[2]])+3) for row in rows]
            if multi:
                if draw:
                    rect(M,top,TW,sum(heights)+14,pale,5)
                top+=7
            for j,row in enumerate(rows):
                if draw:
                    spans(M+dx,top+(heights[j]-size)/2+.82*size,row,width,j+1!=len(rows))
                top+=heights[j]
            top+=lead*(.28 if ref else .42)+(7 if multi else 0)
    return top

def build():
    global c
    OUT.parent.mkdir(parents=True,exist_ok=True)
    c=Canvas(str(OUT),pagesize=A4,pageCompression=1)
    c.setTitle('How evenly can a hexagon be cut?')
    c.setAuthor('Research note')
    c.setSubject('Exact defects, ties and asymptotic counts for convex polyiamond partitions')
    source=(ROOT/'RESEARCH.md').read_text('utf-8')
    source=re.sub(r'\$\$\n([^\n]+)\n\$\$',lambda m:'$$'+m[1]+'$$',source)
    blocks=source.split('\n## ')
    assert len(blocks)==18
    for i,b in enumerate(blocks,1):
        lines=[s.strip() for s in b.splitlines() if s.strip()]
        size=12 if i!=18 else 11.8
        while page(lines,i,size,1.25)>779 and size>9.5:
            size=round(size-.1,2)
        left,right=1.25,1.57
        for _ in range(10):
            mid=(left+right)*.5
            if page(lines,i,size,mid)<772:
                left=mid
            else:
                right=mid
        tail=page(lines,i,size,left,True)
        print(i,round(tail,1),size,round(left,2),lines[0])
        if tail>787:
            raise AssertionError('Too long')
        c.showPage()
    print('Missing:',missing)
    c.save()
    assert len(PdfReader(str(OUT)).pages)==18
    (ROOT/'figures').mkdir(exist_ok=True)
    with fitz.open(str(OUT)) as pdf:
        for name,(n,box) in figures.items():
            pdf[n].get_pixmap(matrix=fitz.Matrix(3,3),clip=fitz.Rect(*box)).save(str(ROOT/'figures'/f'{name}.png'))
        assert all('How evenly' in p.get_text() for p in pdf)
        print('Distinct URLs:',len({a.get('uri') for p in pdf for a in p.get_links() if a.get('uri')}))

if __name__=='__main__':
    build()
