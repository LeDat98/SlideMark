from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

NAVY=RGBColor(0x12,0x2B,0x4A); TEAL=RGBColor(0x0E,0x8A,0x8A); AMBER=RGBColor(0xE8,0x9B,0x1C)
INK=RGBColor(0x23,0x2F,0x3E); GREY=RGBColor(0x5B,0x68,0x78); LIGHT=RGBColor(0xEE,0xF4,0xF6)
WHITE=RGBColor(255,255,255); TEALL=RGBColor(0xD6,0xEC,0xEC); RED=RGBColor(0xB8,0x4A,0x3A); REDL=RGBColor(0xF8,0xE6,0xE1)
FONT="Arial"
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
LAY=prs.slide_layouts[5]

def rect(s,x,y,w,h,fill,shape=MSO_SHAPE.RECTANGLE,line=None):
    r=s.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb=fill
    if line: r.line.color.rgb=line; r.line.width=Pt(1.25)
    else: r.line.fill.background()
    r.shadow.inherit=False
    return r

def fill_tf(tf,paras,size,color,bold=False,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,space=0):
    tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=tf.margin_right=Inches(0.08); tf.margin_top=tf.margin_bottom=Inches(0.04)
    if isinstance(paras,str): paras=[paras]
    for i,p in enumerate(paras):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        para.alignment=align
        if space: para.space_after=Pt(space)
        runs=p if isinstance(p,list) else [(p,{})]
        for t,o in runs:
            r=para.add_run(); r.text=t; f=r.font; f.name=FONT
            f.size=Pt(o.get('size',size)); f.bold=o.get('bold',bold); f.color.rgb=o.get('color',color)

def tb(s,x,y,w,h,paras,size=16,color=INK,bold=False,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,space=0):
    t=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h))
    fill_tf(t.text_frame,paras,size,color,bold,align,anchor,space); return t

def shape_text(r,paras,size,color,bold=False,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,space=0):
    fill_tf(r.text_frame,paras,size,color,bold,align,anchor,space)

def new(title,n,dark=False):
    s=prs.slides.add_slide(LAY)
    bg=s.background.fill; bg.solid(); bg.fore_color.rgb=NAVY if dark else WHITE
    t=s.shapes.title
    t.left,t.top,t.width,t.height=Inches(0.7),Inches(0.4),Inches(11.9),Inches(1.0)
    fill_tf(t.text_frame,title,30,WHITE if dark else NAVY,True,PP_ALIGN.LEFT,MSO_ANCHOR.MIDDLE)
    if not dark:
        rect(s,0.78,1.42,1.0,0.07,AMBER)
        tb(s,12.0,7.0,0.8,0.35,str(n),11,GREY,align=PP_ALIGN.RIGHT)
    return s

def takeaway(s,text,y=6.0,h=0.85):
    rect(s,0.78,y,11.8,h,NAVY)
    rect(s,0.78,y,0.12,h,AMBER)
    t=tb(s,1.1,y,11.3,h,text,17,WHITE,True,anchor=MSO_ANCHOR.MIDDLE)

# 1
s=prs.slides.add_slide(LAY); bg=s.background.fill; bg.solid(); bg.fore_color.rgb=NAVY
rect(s,0,0,0.5,7.5,TEAL); rect(s,1.2,3.95,1.6,0.09,AMBER)
t=s.shapes.title; t.left,t.top,t.width,t.height=Inches(1.2),Inches(1.7),Inches(10.9),Inches(2.1)
fill_tf(t.text_frame,"AI: từ nền tảng đến ứng dụng",54,WHITE,True,anchor=MSO_ANCHOR.BOTTOM)
tb(s,1.2,4.25,10,0.8,"Tổng quan cho người mới bắt đầu",26,TEALL)

# 2
s=new("Nội dung chính",2)
items=[("Nền tảng","AI là gì, lịch sử, cách máy học"),("Công nghệ","Transformer, LLM, đa phương thức"),
("Hệ thống","Agent và RAG"),("Thực tế","Ứng dụng, rủi ro, cách triển khai"),("Lộ trình","Các bước áp dụng trong tổ chức")]
for i,(a,b) in enumerate(items):
    y=1.85+i*1.02
    rect(s,0.78,y,11.8,0.88,LIGHT)
    c=rect(s,0.78,y,0.88,0.88,TEAL); shape_text(c,str(i+1),26,WHITE,True)
    tb(s,1.9,y,2.9,0.88,a,22,NAVY,True,anchor=MSO_ANCHOR.MIDDLE)
    tb(s,4.8,y,7.7,0.88,b,19,INK,anchor=MSO_ANCHOR.MIDDLE)

# 3
s=new("AI, học máy và học sâu: ba lớp lồng nhau",3)
cx,base=3.0,6.85
for d,col in ((5.0,NAVY),(3.5,TEAL),(2.0,AMBER)):
    rect(s,cx-d/2,base-d,d,d,col,MSO_SHAPE.OVAL)
rows=[("Trí tuệ nhân tạo (lớp ngoài)",'Máy làm những việc cần "trí thông minh": suy luận, hiểu ngôn ngữ, nhận diện.',NAVY),
("Học máy (lớp giữa)","Học quy luật từ dữ liệu thay vì viết luật thủ công, càng nhiều dữ liệu càng tốt.",TEAL),
("Học sâu (lớp trong)","Mạng nơ-ron nhiều tầng, nền tảng của AI tạo sinh ngày nay.",AMBER)]
for i,(a,b,col) in enumerate(rows):
    y=1.95+i*1.65
    rect(s,6.2,y,0.14,1.4,col)
    tb(s,6.5,y,6.2,0.45,a,20,NAVY,True)
    tb(s,6.5,y+0.5,6.2,0.95,b,16,INK)

# 4
s=new("Bảy thập kỷ, năm bước ngoặt",4)
ev=[("1956",'Hội thảo Dartmouth đặt tên "trí tuệ nhân tạo"'),("1997","Deep Blue thắng nhà vô địch cờ vua thế giới"),
("2012","AlexNet thắng ImageNet, mở ra kỷ nguyên học sâu"),("2017","Bài báo Transformer giới thiệu cơ chế attention"),
("2022","ChatGPT đưa AI tạo sinh đến đại chúng")]
rect(s,0.9,2.78,11.6,0.07,TEAL)
for i,(y_,t_) in enumerate(ev):
    x=0.78+i*2.4
    tb(s,x,1.9,2.2,0.7,y_,32,TEAL,True)
    rect(s,x+0.1,2.65,0.33,0.33,AMBER,MSO_SHAPE.OVAL)
    tb(s,x,3.3,2.2,2.3,t_,18,INK)
takeaway(s,"Mỗi bước ngoặt mở rộng thứ máy có thể làm được, và đưa AI đến nhiều người hơn.")

# 5
s=new("Máy học theo ba cách chính",5)
cards=[("Có giám sát","Học từ dữ liệu đã có nhãn đúng.","Ví dụ: phân loại thư rác"),
("Không giám sát","Tự tìm cấu trúc trong dữ liệu không nhãn.","Ví dụ: gom nhóm khách hàng"),
("Tăng cường","Thử, sai và nhận phần thưởng để cải thiện.","Ví dụ: điều khiển robot")]
for i,(a,b,c) in enumerate(cards):
    x=0.78+i*4.0
    rect(s,x,1.95,3.8,4.6,LIGHT)
    h=rect(s,x,1.95,3.8,1.1,[NAVY,TEAL,NAVY][i]); shape_text(h,a,24,WHITE,True)
    tb(s,x+0.2,3.3,3.4,1.7,b,19,INK)
    rect(s,x+0.28,5.15,3.24,0.03,AMBER)
    tb(s,x+0.2,5.3,3.4,1.0,c,17,TEAL,True)

# 6
s=new("Transformer đổi cách máy đọc ngôn ngữ",6)
cols=[("Trước 2017: RNN/LSTM",["Đọc tuần tự từng từ","Khó giữ ngữ cảnh dài","Huấn luyện chậm"],GREY,LIGHT),
("Từ 2017: Transformer",["Nhìn toàn câu cùng lúc (attention)","Nắm ngữ cảnh dài tốt hơn","Song song hóa, mở rộng quy mô"],TEAL,TEALL)]
for i,(h,bl,col,bgc) in enumerate(cols):
    x=0.78+i*6.3
    rect(s,x,1.9,5.5,3.85,bgc)
    hh=rect(s,x,1.9,5.5,0.85,col); shape_text(hh,h,22,WHITE,True)
    tb(s,x+0.3,3.0,4.9,2.6,[[("•  ",{'color':AMBER,'bold':True}),(b,{})] for b in bl],19,INK,space=14)
a=rect(s,6.38,3.5,0.55,0.6,AMBER,MSO_SHAPE.RIGHT_ARROW)
takeaway(s,"Attention là nền tảng của các mô hình ngôn ngữ lớn")

# 7
s=new("LLM sinh văn bản từng token",7)
st=[("Token hóa","Cắt văn bản thành các token (mảnh từ)."),("Embedding","Biến mỗi token thành vector số."),
("Attention","Liên kết các token liên quan với nhau."),("Dự đoán","Chọn token kế tiếp theo xác suất.")]
for i,(a,b) in enumerate(st):
    x=0.78+i*3.0
    rect(s,x,1.95,2.75,3.6,LIGHT)
    rect(s,x,1.95,2.75,0.1,TEAL)
    tb(s,x+0.15,2.2,2.5,0.4,f"Bước {i+1}",15,GREY,True)
    tb(s,x+0.15,2.65,2.5,0.6,a,22,NAVY,True)
    tb(s,x+0.15,3.5,2.5,1.9,b,17,INK)
    if i<3: rect(s,x+2.78,3.4,0.2,0.4,AMBER,MSO_SHAPE.RIGHT_ARROW)
takeaway(s,"Lặp lại cho đến khi câu trả lời hoàn chỉnh: token mới được nối vào đầu vào của vòng sau.",5.85,1.0)

# 8
s=new("Đa phương thức: một mô hình, nhiều dữ liệu",8)
g=[("Văn bản","Viết, tóm tắt, dịch và hỗ trợ lập trình."),("Hình ảnh","Nhận diện, mô tả và tạo ảnh từ mô tả."),
("Âm thanh","Nhận dạng giọng nói, đọc văn bản thành tiếng."),("Video","Hiểu nội dung cảnh quay, tạo đoạn phim ngắn.")]
for i,(a,b) in enumerate(g):
    x=0.78+(i%2)*6.0; y=1.95+(i//2)*2.4
    rect(s,x,y,5.8,2.15,LIGHT); rect(s,x,y,0.14,2.15,[TEAL,AMBER,NAVY,TEAL][i])
    tb(s,x+0.45,y+0.3,5.1,0.6,a,26,NAVY,True)
    tb(s,x+0.45,y+1.0,5.1,1.0,b,18,INK)

# 9
s=new("Agent: AI biết lập kế hoạch và hành động",9)
ag=[("1. Quan sát","Nhận mục tiêu và ngữ cảnh.",1.6,1.8),("2. Lập kế hoạch","Chia nhỏ thành các bước.",7.83,1.8),
("3. Hành động","Gọi công cụ, API, tìm kiếm.",7.83,4.5),("4. Đánh giá","Kiểm tra kết quả, điều chỉnh.",1.6,4.5)]
for a,b,x,y in ag:
    rect(s,x,y,3.9,1.75,LIGHT); rect(s,x,y,3.9,0.09,TEAL)
    tb(s,x+0.2,y+0.25,3.5,0.5,a,22,NAVY,True)
    tb(s,x+0.2,y+0.85,3.5,0.8,b,17,INK)
rect(s,6.0,3.2,1.33,1.0,TEAL,MSO_SHAPE.OVAL) if False else None
c=rect(s,5.62,3.45,2.1,0.9,TEAL,MSO_SHAPE.OVAL); shape_text(c,"Vòng lặp agent",16,WHITE,True)
rect(s,5.95,2.4,1.45,0.5,AMBER,MSO_SHAPE.RIGHT_ARROW)
rect(s,9.45,3.62,0.5,0.8,AMBER,MSO_SHAPE.DOWN_ARROW)
rect(s,5.95,5.1,1.45,0.5,AMBER,MSO_SHAPE.LEFT_ARROW)
rect(s,3.4,3.62,0.5,0.8,AMBER,MSO_SHAPE.UP_ARROW)

# 10
s=new("RAG: trả lời dựa trên dữ liệu của bạn",10)
fl=[("Câu hỏi","Người dùng hỏi bằng ngôn ngữ tự nhiên."),("Tìm kiếm","Lấy các đoạn liên quan từ kho tài liệu."),
("Ghép ngữ cảnh","Đưa đoạn tìm được vào prompt, giữ nguồn."),("Trả lời","Mô hình trả lời kèm nguồn để kiểm chứng.")]
for i,(a,b) in enumerate(fl):
    x=0.78+i*3.0
    rect(s,x,1.85,2.75,2.45,LIGHT); rect(s,x,1.85,2.75,0.1,TEAL)
    tb(s,x+0.15,2.05,2.5,0.5,f"{i+1}. {a}",17,NAVY,True)
    tb(s,x+0.15,2.7,2.5,1.5,b,16,INK)
    if i<3: rect(s,x+2.78,2.85,0.2,0.4,AMBER,MSO_SHAPE.RIGHT_ARROW)
x2=0.78+3.0
rect(s,x2+0.97,4.35,0.8,0.5,AMBER,MSO_SHAPE.UP_ARROW)
c=rect(s,x2,4.9,2.75,0.85,NAVY,MSO_SHAPE.CAN); shape_text(c,"Kho tài liệu nội bộ",16,WHITE,True)
takeaway(s,"Tra cứu trước, trả lời sau: giảm bịa đặt vì câu trả lời có nguồn kiểm chứng.",6.0,0.85)

# 11
s=new("AI đã có mặt ở nhiều ngành",11)
data=[("Ngành","Ứng dụng tiêu biểu","Giá trị mang lại"),("Y tế","Đọc ảnh chẩn đoán hỗ trợ bác sĩ","Phát hiện sớm hơn"),
("Tài chính","Phát hiện gian lận, chấm điểm rủi ro","Giảm tổn thất"),("Bán lẻ","Dự báo nhu cầu, gợi ý sản phẩm","Tối ưu tồn kho"),
("Sản xuất","Kiểm tra lỗi bằng thị giác máy","Nâng chất lượng"),("Giáo dục","Trợ giảng cá nhân hóa","Học theo tốc độ riêng")]
gt=s.shapes.add_table(6,3,Inches(0.78),Inches(1.8),Inches(11.8),Inches(3.9)); tbl=gt.table
tblPr=gt._element.graphic.graphicData.tbl.tblPr
tblPr.set('bandRow','0'); tblPr.set('firstRow','1')
for j,w in enumerate((2.4,5.4,4.0)): tbl.columns[j].width=Inches(w)
for i,row in enumerate(data):
    tbl.rows[i].height=Inches(0.65)
    for j,v in enumerate(row):
        c=tbl.cell(i,j); c.fill.solid(); c.fill.fore_color.rgb=NAVY if i==0 else (LIGHT if i%2==0 else WHITE)
        c.vertical_anchor=MSO_ANCHOR.MIDDLE; c.margin_left=Inches(0.15)
        fill_tf(c.text_frame,v,18,WHITE if i==0 else (NAVY if j==0 else INK),i==0 or j==0,anchor=MSO_ANCHOR.MIDDLE)
takeaway(s,"AI hiệu quả nhất khi gắn với một quy trình và một chỉ số đo được.",6.0,0.85)

# 12
s=new("Cơ hội luôn đi cùng rủi ro",12)
cs=[("Lợi ích",["Tăng năng suất ở việc lặp lại","Hỗ trợ ra quyết định bằng dữ liệu","Mở ra sản phẩm và dịch vụ mới"],TEAL,TEALL),
("Rủi ro",["Có thể bịa thông tin (hallucination)","Thiên kiến và rủi ro bảo mật dữ liệu","Phụ thuộc vào nhà cung cấp"],RED,REDL)]
for i,(h,bl,col,bgc) in enumerate(cs):
    x=0.78+i*6.0
    rect(s,x,1.9,5.8,3.85,bgc); hh=rect(s,x,1.9,5.8,0.85,col); shape_text(hh,h,24,WHITE,True)
    tb(s,x+0.3,3.0,5.2,2.6,[[("•  ",{'color':col,'bold':True}),(b,{})] for b in bl],19,INK,space=14)
takeaway(s,"Dùng AI có kiểm soát: luôn có người xác nhận ở khâu quan trọng.")

# 13
s=new("Bốn cách đưa AI vào sản phẩm",13)
tb(s,0.78,1.65,11.8,0.5,"Bắt đầu từ cách đơn giản nhất mà vẫn đáp ứng được nhu cầu.",19,GREY)
op=[("Prompt / API","Độ phức tạp: thấp. Thử nghiệm nhanh, tác vụ chung."),("RAG","Độ phức tạp: trung bình. Trả lời theo tài liệu nội bộ."),
("Tinh chỉnh","Độ phức tạp: cao. Phong cách hoặc tác vụ chuyên biệt."),("Huấn luyện từ đầu","Độ phức tạp: rất cao. Chỉ khi có dữ liệu và ngân sách lớn.")]
for i,(a,b) in enumerate(op):
    y=2.4+i*1.1
    rect(s,0.78,y,11.8,0.95,LIGHT)
    tb(s,1.0,y,3.3,0.95,a,21,NAVY,True,anchor=MSO_ANCHOR.MIDDLE)
    for k in range(4):
        rect(s,4.4+k*0.42,y+0.3,0.34,0.35,TEAL if k<=i else RGBColor(0xC9,0xD3,0xDA))
    tb(s,6.3,y,6.2,0.95,b,17,INK,anchor=MSO_ANCHOR.MIDDLE)

# 14
s=new("Lộ trình áp dụng theo bốn giai đoạn",14)
ph=[("Thí điểm",["Chọn 1 bài toán nhỏ, rõ giá trị","Đo kết quả trước và sau"]),("Mở rộng",["Nhân rộng sang các nhóm liên quan","Tích hợp vào quy trình hiện có"]),
("Chuẩn hóa",["Quy tắc về dữ liệu và bảo mật","Tiêu chí đánh giá chất lượng"]),("Tối ưu",["Theo dõi hiệu quả liên tục","Cải tiến mô hình và quy trình"])]
rect(s,1.2,2.4,11.0,0.06,TEAL)
for i,(a,bl) in enumerate(ph):
    x=0.78+i*3.0
    c=rect(s,x+0.05,1.95,0.9,0.9,[TEAL,TEAL,NAVY,NAVY][i],MSO_SHAPE.OVAL); shape_text(c,str(i+1),28,WHITE,True)
    rect(s,x,3.1,2.8,3.4,LIGHT)
    tb(s,x+0.15,3.25,2.5,0.55,a,23,NAVY,True)
    tb(s,x+0.15,4.0,2.5,2.4,[[("•  ",{'color':AMBER,'bold':True}),(b,{})] for b in bl],17,INK,space=12)

# 15
s=prs.slides.add_slide(LAY); bg=s.background.fill; bg.solid(); bg.fore_color.rgb=NAVY
rect(s,0,0,0.5,7.5,TEAL); rect(s,1.2,3.95,1.6,0.09,AMBER)
t=s.shapes.title; t.left,t.top,t.width,t.height=Inches(1.2),Inches(1.7),Inches(10.9),Inches(2.1)
fill_tf(t.text_frame,"Giá trị của AI đến từ cách dùng",46,WHITE,True,anchor=MSO_ANCHOR.BOTTOM)
tb(s,1.2,4.25,10.5,0.8,"Chọn một bài toán, thử trong 4 tuần, rồi quyết định.",26,TEALL)

prs.save("deck.pptx")
