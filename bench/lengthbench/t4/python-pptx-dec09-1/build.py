from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

NAVY=RGBColor(0x1B,0x36,0x5D); TEAL=RGBColor(0x1F,0x8A,0x9E); ORG=RGBColor(0xE0,0x7B,0x1F)
GRAY=RGBColor(0x59,0x62,0x6E); LIGHT=RGBColor(0xEE,0xF2,0xF7); WHITE=RGBColor(255,255,255); INK=RGBColor(0x22,0x2B,0x36)
FONT="Meiryo"
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
blank=prs.slide_layouts[6]
TOTAL=15

def rect(s,x,y,w,h,fill,shape=MSO_SHAPE.RECTANGLE,line=None):
    r=s.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb=fill
    if line: r.line.color.rgb=line; r.line.width=Pt(1)
    else: r.line.fill.background()
    r.shadow.inherit=False
    return r

def tb(s,x,y,w,h,text,size=18,bold=False,color=INK,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.MIDDLE,shape=None):
    t=shape or s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    tf=t.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=tf.margin_right=Inches(0.12); tf.margin_top=tf.margin_bottom=Inches(0.05)
    lines=text if isinstance(text,list) else [text]
    for i,l in enumerate(lines):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment=align
        r=p.add_run(); r.text=l; f=r.font; f.size=Pt(size); f.bold=bold; f.color.rgb=color; f.name=FONT
        rPr=r._r.get_or_add_rPr()
        from lxml import etree
        ea=etree.SubElement(rPr,'{http://schemas.openxmlformats.org/drawingml/2006/main}ea'); ea.set('typeface',FONT)
    return t

def card(s,x,y,w,h,text,size=18,fill=LIGHT,color=INK,bold=False,align=PP_ALIGN.LEFT):
    r=rect(s,x,y,w,h,fill); tb(s,0,0,0,0,text,size,bold,color,align,shape=r); return r

def base(title,n):
    s=prs.slides.add_slide(blank)
    rect(s,0,0,13.333,1.05,NAVY); rect(s,0,1.05,13.333,0.06,ORG)
    tb(s,0.5,0.1,12.3,0.85,title,28,True,WHITE)
    tb(s,0.5,7.05,8,0.35,"北斗クラウド株式会社 取締役会資料",10,False,GRAY)
    tb(s,11.8,7.05,1.1,0.35,f"{n} / {TOTAL}",10,False,GRAY,PP_ALIGN.RIGHT)
    return s

def table(s,x,y,w,h,rows,colw,size=18,hl_row=None):
    gs=s.shapes.add_table(len(rows),len(rows[0]),Inches(x),Inches(y),Inches(w),Inches(h))
    t=gs.table
    for i,cw in enumerate(colw): t.columns[i].width=Inches(cw)
    for r,row in enumerate(rows):
        t.rows[r].height=Inches(h/len(rows))
        for c,v in enumerate(row):
            cell=t.cell(r,c); cell.vertical_anchor=MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY if r==0 else (RGBColor(0xFD,0xEB,0xD6) if r==hl_row else (LIGHT if r%2==0 else WHITE))
            tf=cell.text_frame; tf.word_wrap=True
            p=tf.paragraphs[0]; p.alignment=PP_ALIGN.LEFT if c==0 else PP_ALIGN.CENTER
            run=p.add_run(); run.text=v; run.font.size=Pt(size); run.font.name=FONT
            run.font.bold=(r==0 or c==0 or r==hl_row); run.font.color.rgb=WHITE if r==0 else INK
    return t

def notes(s,t): s.notes_slide.notes_text_frame.text=t

# 1
s=prs.slides.add_slide(blank)
rect(s,0,0,13.333,7.5,NAVY); rect(s,0.8,3.55,2.5,0.07,ORG)
tb(s,0.8,1.9,11.7,1.5,"北斗クラウド 中期経営計画 2027–2029",44,True,WHITE,anchor=MSO_ANCHOR.BOTTOM)
tb(s,0.8,3.8,11.7,0.9,"北斗クラウド株式会社 取締役会資料 2027年4月",22,False,RGBColor(0xD6,0xE2,0xF0),anchor=MSO_ANCHOR.TOP)

# 2
s=base("社長メッセージ",2)
card(s,0.7,1.5,11.9,2.2,"3年で売上を2倍、営業利益率を20%へ",40,NAVY,WHITE,True)
card(s,0.7,4.0,5.85,2.7,"顧客の業務時間を年間1,000万時間削減する",26,LIGHT,NAVY,True)
card(s,6.75,4.0,5.85,2.7,"「現場が使い続けるSaaS」をつくる",26,LIGHT,NAVY,True)
rect(s,0.7,4.0,0.12,2.7,TEAL); rect(s,6.75,4.0,0.12,2.7,TEAL)

# 3
s=base("市場環境",3)
items=["国内の中小企業向けSaaS市場は2026年の1.2兆円から2029年に2.1兆円へ","クラウド会計の導入率は中小企業で38%","人手不足を理由にITを導入した企業は前年比+22%","競合上位3社のシェア合計は41%"]
for i,t in enumerate(items):
    x=0.7+(i%2)*6.1; y=1.5+(i//2)*2.7
    card(s,x,y,5.8,2.45,t,24,LIGHT,INK,True)
    rect(s,x,y,5.8,0.1,TEAL if i else ORG)

# 4
s=base("2029年度の数値目標",4)
kp=[("売上高","420億円","（2026年度 210億円）"),("営業利益率","20%","（同 11%）"),("ARR","380億円",""),("解約率","年0.8%以下","（同 1.4%）"),("有料顧客数","48,000社","（同 26,000社）")]
pos=[(0.7,1.5),(4.8,1.5),(8.9,1.5),(2.75,4.3),(6.85,4.3)]
for (l,v,sub),(x,y) in zip(kp,pos):
    rect(s,x,y,3.75,2.55,LIGHT); rect(s,x,y,3.75,0.5,NAVY)
    tb(s,x,y,3.75,0.5,l,18,True,WHITE,PP_ALIGN.CENTER)
    tb(s,x,y+0.6,3.75,1.1,v,36,True,ORG if l=="売上高" else NAVY,PP_ALIGN.CENTER)
    if sub: tb(s,x,y+1.75,3.75,0.6,sub,18,False,GRAY,PP_ALIGN.CENTER)

# 5
s=base("顧客セグメント別の売上構成（2026年度）",5)
cd=CategoryChartData(); cd.categories=["製造業","卸・小売","建設・不動産","サービス業","その他"]; cd.add_series("構成比",(31,24,18,15,12))
gf=s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED,Inches(0.7),Inches(1.4),Inches(11.9),Inches(5.4),cd); ch=gf.chart
ch.has_legend=False; ch.has_title=False
pl=ch.plots[0]; pl.gap_width=45; pl.has_data_labels=True
dl=pl.data_labels; dl.number_format='0"%"'; dl.number_format_is_linked=False; dl.position=XL_LABEL_POSITION.OUTSIDE_END
dl.font.size=Pt(22); dl.font.bold=True; dl.font.name=FONT
ser=pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb=NAVY
pt=ser.points[0]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb=ORG
ca=ch.category_axis; ca.reverse_order=True; ca.tick_labels.font.size=Pt(22); ca.tick_labels.font.name=FONT; ca.format.line.color.rgb=GRAY
va=ch.value_axis; va.visible=False; va.has_major_gridlines=False; va.maximum_scale=38; va.minimum_scale=0

# 6
s=base("3年間のプロダクト計画",6)
plan=[("2027年度","在庫管理と請求書の自動照合をリリース"),("2028年度","AIによる資金繰り予測を全プランに搭載"),("2029年度","業種別テンプレートを30業種に拡大")]
rect(s,0.7,2.55,11.9,0.08,GRAY)
for i,(y_,t) in enumerate(plan):
    x=0.7+i*4.05
    rect(s,x+1.5,2.35,0.45,0.45,ORG,MSO_SHAPE.OVAL)
    tb(s,x,1.45,3.8,0.8,y_,28,True,NAVY,PP_ALIGN.CENTER)
    card(s,x,3.1,3.8,2.2,t,22,LIGHT,INK,True,PP_ALIGN.CENTER)
card(s,0.7,5.7,11.9,1.0,"各年度の第1四半期に大型リリース、第3四半期に改善リリース",22,NAVY,WHITE,True,PP_ALIGN.CENTER)

# 7
s=base("競合との比較",7)
table(s,0.7,1.5,11.9,4.6,[["","月額","導入日数","サポート満足度","API連携数"],
 ["北斗クラウド","月額9,800円","導入日数3日","サポート満足度92%","API連携数120"],
 ["A社","月額12,000円","導入日数10日","サポート満足度85%","API連携数80"],
 ["B社","月額7,500円","導入日数5日","サポート満足度78%","API連携数45"]],[2.3,2.4,2.3,2.6,2.3],18,hl_row=1)

# 8
s=base("価格改定の方針",8)
pr=["2027年10月からスタンダードプランを9,800円から10,800円へ","既存顧客は12か月間据え置き","年間契約の割引率を10%から15%へ拡大","解約率への影響は+0.2ptと想定し、サポート体制で吸収する"]
for i,t in enumerate(pr):
    y=1.5+i*1.35
    r=rect(s,0.7,y,1.0,1.15,ORG if i==0 else NAVY); tb(s,0,0,0,0,str(i+1),32,True,WHITE,PP_ALIGN.CENTER,shape=r)
    card(s,1.7,y,10.9,1.15,t,24,LIGHT,INK,i==0)
notes(s,"価格は競合A社より安く保ちつつ、割引拡大で年間契約への移行を促し、収益の安定化を狙います。")

# 9
s=base("組織の変更",9)
og=["カスタマーサクセス部を営業本部から独立させ、2027年7月に発足","AI開発室を新設、2027年度中に20名体制","地方拠点（福岡・札幌）を営業所から支社へ格上げ","執行役員にCS担当を1名追加"]
for i,t in enumerate(og):
    x=0.7+(i%2)*6.1; y=1.5+(i//2)*2.7
    card(s,x,y,5.8,2.45,t,24,LIGHT,INK,True); rect(s,x,y,0.12,2.45,TEAL)

# 10
s=base("主なリスクと対策",10)
rk=[("大手の参入による価格競争","業種特化機能で差別化"),("採用難","リファラル採用比率を40%へ、年収テーブル改定"),("セキュリティ事故","ISMAP取得を2028年度に完了"),("為替・クラウド費用の上昇","複数クラウド契約で年5%の原価低減")]
table(s,0.7,1.5,11.9,5.0,[["リスク","対策"]]+[list(r) for r in rk],[5.0,6.9],22)

# 11
s=base("投資配分（3年間 合計150億円）",11)
cd=CategoryChartData(); cd.categories=["プロダクト開発","営業・マーケティング","人材採用・育成","セキュリティ・基盤"]; cd.add_series("投資額",(70,40,25,15))
gf=s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED,Inches(0.7),Inches(1.4),Inches(11.9),Inches(5.4),cd); ch=gf.chart
ch.has_legend=False; ch.has_title=False
pl=ch.plots[0]; pl.gap_width=60; pl.has_data_labels=True
dl=pl.data_labels; dl.number_format='0"億円"'; dl.number_format_is_linked=False; dl.position=XL_LABEL_POSITION.OUTSIDE_END
dl.font.size=Pt(24); dl.font.bold=True; dl.font.name=FONT
ser=pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb=NAVY
pt=ser.points[0]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb=ORG
ca=ch.category_axis; ca.tick_labels.font.size=Pt(20); ca.tick_labels.font.name=FONT
va=ch.value_axis; va.visible=False; va.has_major_gridlines=False; va.maximum_scale=82; va.minimum_scale=0

# 12
s=base("採用計画",12)
table(s,0.7,1.5,11.9,3.4,[["年度","採用数","うちエンジニア"],["2027年度","120名","うちエンジニア60名"],["2028年度","150名","うちエンジニア80名"],["2029年度","180名","うちエンジニア90名"]],[3.4,3.5,5.0],22)
card(s,0.7,5.3,11.9,1.3,"女性管理職比率を2029年度に25%へ（2026年度 14%）",26,NAVY,WHITE,True,PP_ALIGN.CENTER)

# 13
s=base("お客様の声",13)
rect(s,1.2,1.7,0.12,3.6,ORG)
tb(s,1.5,1.6,10.6,3.8,"「月末の締め作業が3日から半日になった。現場が自分で使えるのが一番の違いです」",34,True,NAVY)
tb(s,1.5,5.6,10.6,0.8,"— 株式会社三浦製作所 経理部長",22,False,GRAY,PP_ALIGN.RIGHT)

# 14
s=base("地域展開",14)
rg=[("2027年度","福岡・札幌で地域密着の導入支援を開始"),("2028年度","名古屋・広島に拠点を追加"),("2029年度","台湾で日系企業向けに提供開始")]
for i,(y_,t) in enumerate(rg):
    x=0.7+i*4.05
    ch_=rect(s,x,1.5,3.9,0.9,NAVY,MSO_SHAPE.PENTAGON); tb(s,0,0,0,0,y_,24,True,WHITE,PP_ALIGN.CENTER,shape=ch_)
    card(s,x,2.6,3.7,2.5,t,22,LIGHT,INK,True,PP_ALIGN.CENTER)
card(s,0.7,5.5,11.9,1.1,"各拠点で地元の会計事務所と提携し、紹介経由の契約を全体の30%へ",24,ORG,WHITE,True,PP_ALIGN.CENTER)

# 15
s=base("取締役会への依頼事項",15)
rq=["中期経営計画の承認","投資枠150億円の承認","価格改定（2027年10月実施）の承認","組織変更（CS部独立・AI開発室新設）の承認"]
for i,t in enumerate(rq):
    y=1.5+i*1.35
    r=rect(s,0.7,y,1.0,1.15,TEAL); tb(s,0,0,0,0,str(i+1),32,True,WHITE,PP_ALIGN.CENTER,shape=r)
    card(s,1.7,y,10.9,1.15,t,26,LIGHT,INK,True)
notes(s,"本日は以上四点について、ご審議のうえ承認をお願いいたします。")

prs.save("deck.pptx")
