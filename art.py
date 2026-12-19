"""九幅可编辑 SVG 版式。全部尺寸采用内部设计坐标。"""
from pathlib import Path
import html,json,base64
ROOT=Path(__file__).resolve().parent

ink='#152f32'; red='#b62a18'; ivory='#fff2cf'; gold='#ffbd32'; pale='#ffe2aa'; dark='#522114'
def g(body,trans='',other=''):return f'<g transform="{trans}" {other}>{body}</g>'
def path(d,c='none',s='none',w=0):return f'<path d="{d}" fill="{c}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def el(x,y,a,b,c,s='none',w=0):return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{c}" stroke="{s}" stroke-width="{w}"/>'
def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
def t(x,y,txt,sz,c=ink,anc='start',serif=False,wt=800,ls=0):
    fam='Noto Serif SC,Source Han Serif SC,SimSun,serif' if serif else 'Noto Sans SC,Microsoft YaHei,sans-serif'
    return f'<text font-family="{fam}" font-size="{sz}" font-weight="{wt}" x="{x}" y="{y}" letter-spacing="{ls}" text-anchor="{anc}" fill="{c}">{html.escape(txt)}</text>'
def at(body,x,y,s=1,rot=0):return g(body,f'translate({x} {y}) rotate({rot}) scale({s})')
def stroke(d,c,w):return path(d,'none',c,w)
DEFAULT=json.loads((ROOT/'价目.json').read_text('utf-8-sig'))
def cen(y,s,z,c=ink,ser=True,w=900):
    return t(500,y,s,z,c,'middle',ser,w)
def dynamic(key,x,y,st,size,c=ink,anc='start',ser=False):
    return t(x,y,st,size,c,anc,ser,850).replace('<text ',f'<text id="{key}" ')
wine='#b7350f';bone='#fff2d8';honey='#ffcb63';pine='#57210d'
lacquer='#992407';paprika='#aa2b0c';egg='#ffcb65';silk='#fff2d7';brown='#56210d'
def heading(c,second,right):
    return (t(50,96,'陶仙居',67,c,serif=True,wt=900,ls=4)+stroke('M299 42V99',second,2)+
        t(328,84,'汉口过早',34,second,wt=770,ls=4)+t(950,85,right,34,c,'end',wt=700,ls=1)+
        stroke('M50 130H950',second,2)+stroke('M50 137H950',second,1))
def frame(x,y,w,h,color):
    return path(f'M{x} {y}h{w}v{h}h-{w}Z','none',color,2)
def imprint(y,c):
    return t(948,y,'配图示意  /  AI 辅助排版',22,c,'end',wt=580)
def poster1():
    a=heading(silk,egg,'06:00 – 13:00')
    a+=rect(0,1088,1000,328,silk)
    a+=rect(257,338,743,750,egg)
    a+=photo('招牌整碗',264,345,736,743)
    for j,txt in enumerate('鱼籽炸酱面'):
        a+=t(134,318+j*178,txt,171,egg if j<2 else silk,'middle',True,900)
    a+=t(260,236,'一勺鲤鱼籽，拌进汉口的早晨',50,silk,serif=True,wt=900)
    a+=t(264,301,'1992 年开在花楼街，后来搬到鄱阳街。',33,egg,wt=650)
    a+=frame(54,1119,225,251,lacquer)+photo('白盘烧梅',61,1126,211,237)
    a+=t(317,1189,'配一盘现蒸烧梅',64,lacquer,serif=True,wt=900)
    a+=t(319,1254,'一份四个，两人分着吃。',38,brown,wt=680)
    a+=stroke('M319 1287H948','#cd9055',2)
    a+=t(320,1348,'财鱼  ·  虾仁  ·  香菇',33,lacquer,wt=780)
    a+=imprint(1347,brown)
    return svg(a,lacquer)
def poster2():
    a=heading(brown,paprika,'鱼籽炸酱面')
    a+=cen(285,'这一勺，趁热拌',126,lacquer)
    a+=cen(369,'葱花底下，藏着一粒粒鲤鱼籽。',44,brown,True,760)
    a+=frame(50,415,528,400,'#bb7536')+photo('鱼籽特写',58,423,512,384)
    for i,(action,detail) in enumerate([('探到底','筷子伸到碗底'),('往上挑','挑起一小束面'),('翻回来','让酱裹住面条')]):
        y=469+148*i
        a+=el(649,y-22,32,32,paprika)+t(649,y-10,str(i+1),36,silk,'middle',wt=830)+t(702,y,action,59,lacquer,serif=True,wt=900)
        a+=t(620,y+54,detail,33,brown,wt=620)
        if i<2:a+=stroke(f'M620 {y+72}H950','#c78850',1.7)
    a+=rect(0,863,1000,553,lacquer)
    a+=t(50,947,'拌好面，再来一口烧梅',55,silk,serif=True,wt=900)+stroke('M644 927H771',egg,2)+t(951,938,'一份四个',35,egg,'end')
    for j,(name,dish,detail) in enumerate([('财鱼烧梅蒸笼','财鱼烧梅','糯米用财鱼汤泡过'),('香菇瘦肉烧梅','香菇瘦肉烧梅','薄皮裹着香菇和瘦肉')]):
        x=51+j*462
        a+=photo(name,x,983,436,239)
        a+=t(x,1284,dish,47,egg,serif=True,wt=900)
        a+=t(x,1334,detail,32,silk,wt=600)
    a+=imprint(1377,silk)
    return svg(a,silk)


def photo(name,x,y,w,h):
    mime='png' if name in ('财鱼烧梅蒸笼','香菇瘦肉烧梅') else 'jpeg'
    file=ROOT/'实拍'/(name+('.png' if mime=='png' else '.jpg'))
    if not file.exists():
        soup=name in ('招牌整碗','鱼籽特写')
        a=rect(0,0,500,420,'#D9995A' if soup else '#D3AB79')
        a+=''.join(stroke('M0 %d Q230 %d 500 %d'%(i,i+35,i-2),'#bc8150',2) for i in range(12,420,42))
        a+=el(257,222,197,191,'#A65C35')+el(250,208,191,189,'#FCF7E4')+el(250,208,166,164,'#fee1a9' if soup else '#ECE4CC','#9a471c',3)
        if soup:
            a+=''.join(stroke('M140 %d C280 %d 175 %d 368 %d'%(125+i,55+i,245+i,134+i),'#C78427',6) for i in range(-4,158,13))
            a+=el(255,201,98,78,'#924623')
            a+=''.join(el(182+(i*41)%145,155+(i*59)%94,5,5,'#F29125' if i%5 else '#64A552') for i in range(93))
        else:
            for cx,cy in [(180,139),(320,139),(180,276),(320,276)]:
                a+=el(cx,cy+4,62,61,'#be9d68')+el(cx,cy,59,58,'#fff3d1')+el(cx,cy,33,32,'#bc682c')
                a+=''.join(el(cx-23+(i*7)%45,cy-17+(i*19)%34,5,3,'#fad483') for i in range(22))
        return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 500 420" preserveAspectRatio="xMidYMid slice">{a}</svg>'
    data=base64.b64encode(file.read_bytes()).decode('ascii')
    return f'<image data-source="{name}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMaxYMax slice" href="data:image/{mime};base64,{data}"/>'

def menu():
    a=rect(0,0,1000,164,'#992909')+t(41,83,'陶仙居',64,bone,serif=True,ls=4)
    a+=t(46,135,'06:00 – 13:00',32,honey)+t(949,119,'过早菜单',94,bone,'end',True,900)
    a+=rect(0,164,1000,232,'#ffdea0')+stroke('M504 191V369','#c7864d',2)
    a+=photo('招牌整碗',41,194,204,168)+photo('财鱼烧梅蒸笼',529,194,225,168)
    for i,x,word in [(0,267,'鱼籽炸酱面'),(12,768,'财鱼烧梅')]:
        d=DEFAULT[i]
        a+=t(x,265,word,39,pine,serif=True,wt=900)+dynamic('hero'+str(i),x,330,f'{d["cents"]//100} 元/{d["unit"]}',34,wine)

    for x,y,ttl in [(41,470,'炸酱面 / 粉'),(41,946,'汤粉与面食'),(550,470,'现蒸烧梅'),(550,751,'饮品'),(550,1095,'速冻烧梅')]:
        a+=t(x,y,ttl,42,red,serif=True,wt=900)
    a+=t(949,1092,'40 个 / 斤',26,red,'end')
    for r in DEFAULT:
        i=r['id'];x=42 if i<11 else 552
        y=(534+i*63 if i<6 else 1010+(i-6)*63 if i<11 else 534+(i-11)*63 if i<14 else 815+(i-14)*63 if i<18 else 1159+(i-18)*63)
        w=453 if i<11 else 397
        name=r['name'];unit=r['unit'];price=r['cents']//100
        line=stroke(f'M{x} {y-43}h{w}','#c4af88',1.6)+t(x,y,name,32 if i<11 else 31,pine,wt=750)
        line+=f'<text data-price="{i}" x="{x+w}" y="{y-1}" font-family="Noto Sans SC,Microsoft YaHei,sans-serif" font-weight="700" font-size="28" text-anchor="end" fill="{red}">{price} 元/{unit}</text>'
        a+=f'<g data-dish="{i}" data-name="{name}" data-unit="{unit}" data-cents="{r["cents"]}">{line}</g>'
    a+=rect(0,1324,1000,91,'#992909')+t(44,1383,'面或粉请在点单时选择，供应以当日为准。',28,bone)+t(954,1383,'配图示意  /  AI 辅助排版',23,bone,'end',wt=600)
    return svg(a,'#fff8e9')
def svg(body,bg,h=1414.285714):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {h}" width="1000" height="{h}" lang="zh-CN">'+rect(0,0,1000,h,bg)+body+'</svg>'
cream='#fff4dd'
chili='#a5290b'
chestnut='#4c1c0b'
amber='#ffca62'
def socialcard(i,a,bg,head,foot,note):
    a+=t(50,74,'陶仙居',44,head,serif=True,wt=900,ls=3)+t(242,71,'汉口过早',29,head,wt=650,ls=4)
    a+=stroke('M215 39V76',head,1.8)+t(949,71,f'0{i}  /  06',32,head,'end',wt=750,ls=1)
    a+=stroke('M52 104H948',head,2)
    a+=t(51,1294,note,27,foot,wt=700,ls=2)+t(949,1294,'配图示意  /  AI 辅助排版',24,foot,'end',wt=550)
    return svg(a,bg,1333.333333)
def title(x,y,txt,z,c):
    return t(x,y,txt,z,c,serif=True,wt=900)
def body(x,y,txt,z,c):
    return t(x,y,txt,z,c,wt=590)
def social():
    a=photo('招牌整碗',0,0,1000,1252)
    a+='<defs><linearGradient id="shade" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8a1e06"/><stop offset=".48" stop-color="#a12708" stop-opacity=".96"/><stop offset=".77" stop-color="#6e2004" stop-opacity=".63"/><stop offset="1" stop-color="#571a00" stop-opacity="0"/></linearGradient></defs>'
    a+=rect(0,0,1000,500,'url(#shade)')+t(520,278,'鱼籽也能拌面？',132,cream,'middle',True,900)
    a+=cen(370,'鄱阳街上，来碗鱼籽炸酱面',47,amber,True,800)
    yield '01-bowl',socialcard(1,a,chili,cream,cream,'武汉  ·  鄱阳街 81 号')

    a=title(45,246,'葱花底下，是鲤鱼籽',96,chili)
    a+=photo('鱼籽特写',51,300,898,673)
    a+=title(49,1085,'1992',90,chili)+t(58,1150,'花楼街开店',33,chestnut,wt=750)
    a+=stroke('M306 1021V1197','#dcad73',2)
    for j,txt in enumerate(['陶师傅用武汉人拌热干面的手法，','把鲤鱼籽酱拌进面里。后来，','小店从花楼街搬到了鄱阳街。']):
        a+=body(348,1065+61*j,txt,37,chestnut)
    a+=stroke('M52 1232H948','#d09f67',2)
    yield '02-story',socialcard(2,a,cream,chestnut,chili,'一碗面的来历')

    a=title(46,268,'面一上桌，趁热拌',109,cream)
    a+='<defs><clipPath id="noodleCrop"><rect x="452" y="348" width="548" height="872"/></clipPath></defs><g clip-path="url(#noodleCrop)">'+photo('招牌整碗',45,-53,955,1273)+'</g>'
    for j,(action,tip) in enumerate([('探到底','筷子伸进碗底。'),('往上挑','挑起一小束面。'),('翻回来','把鱼籽酱拌匀。')]):
        y=411+285*j
        a+=t(54,y,f'0{j+1}',40,amber,wt=800)+stroke(f'M131 {y-13}H388',amber,2)
        a+=title(48,y+106,action,78,cream)+body(52,y+176,tip,37,cream)
    yield '03-lift',socialcard(3,a,chili,cream,cream,'鱼籽炸酱面  ·  拌面三步')

    a=rect(0,0,1000,1246,'#991d0e')+photo('白盘烧梅',45,31,910,1213.3333)
    a+='<defs><linearGradient id="warm" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#771906"/><stop offset=".84" stop-color="#941900" stop-opacity=".95"/><stop offset="1" stop-color="#a02308" stop-opacity="0"/></linearGradient></defs>'
    a+=rect(0,0,1000,272,'url(#warm)')+cen(230,'再来一盘烧梅？',103,cream)
    a+=rect(45,1036,646,142,cream)+title(72,1130,'一份四个',68,chili)+body(383,1128,'两人分着吃',41,chestnut)
    yield '04-shao',socialcard(4,a,chestnut,cream,cream,'现蒸烧梅  ·  一盘四个')

    a=title(47,245,'这一笼，选哪种馅？',96,chili)
    a+=photo('财鱼烧梅蒸笼',50,319,552,413)+photo('香菇瘦肉烧梅',398,774,552,414)
    a+=title(643,448,'财鱼烧梅',62,chili)
    for j,txt in enumerate(['馅里有鱼肉，','连糯米也用','财鱼汤泡过。']):
        a+=body(647,536+j*53,txt,36,chestnut)
    a+=title(48,897,'香菇瘦肉',65,chili)
    for j,txt in enumerate(['筷子轻轻一拨，','薄皮底下藏着','香菇和肉馅。']):
        a+=body(52,986+j*54,txt,36,chestnut)
    a+=stroke('M52 1232H948','#d09f67',2)
    yield '05-store',socialcard(5,a,cream,chestnut,chili,'两种烧梅  ·  看馅选口味')

    a=title(46,250,'鄱阳街过早小票',105,cream)
    a+=rect(51,319,898,883,cream)
    a+=title(98,435,'陶仙居',75,chili)+t(896,428,'06:00 – 13:00',44,chestnut,'end')
    a+=body(100,521,'武汉市江岸区鄱阳街 81 号',42,chestnut)
    for j,(name,dish,price) in enumerate([('招牌整碗','鱼籽炸酱面','18 元 / 碗'),('财鱼烧梅蒸笼','财鱼烧梅','12 元 / 4 个')]):
        y=616+169*j
        a+=photo(name,102,y,181,135)+title(316,y+88,dish,54,chestnut)+t(895,y+87,price,42,chili,'end')
    for y in (567,972):
        a+=''.join(rect(102+k*23,y,13,3,'#c69a6b') for k in range(35))
    a+=title(101,1089,'两样单点合计',53,chestnut)+t(898,1091,'30 元',89,chili,'end',wt=900)
    a+=body(104,1158,'价格、供应及营业时间以门店当日公示为准。',31,chestnut)
    yield '06-guide',socialcard(6,a,chili,cream,cream,'到店指南  ·  留着过早用')


if __name__=='__main__':
    folder=ROOT/'源文件'
    folder.mkdir(exist_ok=True)

    for name,body in [('海报一-鱼籽炸酱面',poster1()),('海报二-趁热拌',poster2()),('菜单-鄱阳街过早',menu()),*social()]:
        if not name[0].isdigit():
            mm='297mm" height="420mm' if name.startswith('菜单') else '420mm" height="594mm'
            body=body.replace('width="1000" height="1414.285714" lang',f'width="{mm}" lang')
        (folder/(name+'.svg')).write_text(body,'utf8')



