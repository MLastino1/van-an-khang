#!/usr/bin/env python3
"""Sinh website tĩnh Vạn An Khang từ products.json. Đổi domain: sửa SITE_URL rồi chạy lại."""
import json, os, html
SITE_URL = "https://vanankhang.vn"  # placeholder — thay bằng domain thật khi có
ROOT = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(ROOT, "products.json"), encoding="utf-8"))
P, CATS = D["products"], D["categories"]
PHONE, ZALO, EMAIL = "0989474285", "https://zalo.me/0989474285", "gomsuvanankhang@gmail.com"
CAT_DESC = {
 "Gốm Mộc": "Đất đỏ mộc mạc, phù điêu giữ nguyên sắc gốm nung.",
 "Gốm Vẽ Nhũ": "Cùng mẫu đất đỏ, phù điêu vẽ nhũ vàng nổi bật trên nền sẫm.",
 "Gốm Dát Vàng": "Phù điêu dát vàng rực rỡ, trang trọng và nổi bật.",
 "Gốm Xanh Ngọc Lục Bảo": "Men xanh ngọc lục bảo sâu, điểm hoa văn vàng và đỏ.",
}
def esc(s): return html.escape(str(s), quote=True)
def head(title, desc, path, img="vak-01-1.webp", schema="", ogtype="website"):
    url = SITE_URL + path
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}"><meta property="og:site_name" content="VẠN AN KHANG">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE_URL}/assets/img/{img}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{SITE_URL}/assets/img/{img}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;0,800;1,500;1,600&family=Be+Vietnam+Pro:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">{schema}</head><body>"""
HEADER = f"""<header><div class="wrap hbar">
<a class="logo" href="/"><b>VẠN AN KHANG</b><span>QUÁCH · TIỂU · BÁT TRÀNG</span></a>
<nav><a href="/van-an-khang/#loai">Bốn Loại Gốm</a><a href="/bo-suu-tap/">Bộ Sưu Tập</a><a href="/van-an-khang/#sosanh">So Sánh</a><a href="/lien-he/">Liên Hệ</a></nav>
<a class="hcall" data-track="click_call" href="tel:{PHONE}">Gọi {PHONE}</a></div></header>"""
FOOT = f"""<div class="contact" id="lienhe"><div class="wrap"><div class="cgrid">
<div class="reveal"><p class="eyebrow">Liên Hệ</p><h2>Trao đổi với<br><em>Vạn An Khang</em></h2>
<p class="sub">Giá liên hệ — gọi, chat Zalo hoặc gửi email, ghi mã bộ quan tâm (VAK-01 → VAK-12) để được tư vấn đúng bộ.</p>
<a class="btn" data-track="click_call" href="tel:{PHONE}">Gọi {PHONE}</a>
<a class="btn ghostb" data-track="click_email" href="mailto:{EMAIL}">Gửi Email</a>
<a class="btn btn-zalo" data-track="click_zalo" href="{ZALO}" target="_blank" rel="noopener" style="margin-left:12px">Chat Zalo</a></div>
<div class="info reveal"><h3>Cty TNHH Gốm Sứ Vạn An Khang</h3><dl>
<dt>MST</dt><dd>0111545746</dd>
<dt>Địa Chỉ</dt><dd>thôn 1 Giang Cao, xã Bát Tràng, Hà Nội</dd>
<dt>Giám Đốc</dt><dd>Trần Thị Huê</dd>
<dt>Điện Thoại</dt><dd><a data-track="click_call" href="tel:{PHONE}">{PHONE}</a></dd>
<dt>Gmail</dt><dd><a data-track="click_email" href="mailto:{EMAIL}">{EMAIL}</a></dd>
<dt>STK</dt><dd>22855868 — Ngân hàng VietinBank, chi nhánh Chương Dương</dd>
</dl></div></div>
<footer><span>© Cty TNHH Gốm Sứ Vạn An Khang</span>
<span><a href="/chinh-sach/">Chính Sách</a> · Thông số ghi theo tài liệu nhà sản xuất, kèm sai số. Ảnh sản phẩm là ảnh thật.</span></footer>
</div></div>
<div class="modal" id="modal" role="dialog" aria-modal="true" aria-label="Xem nhanh sản phẩm">
<div class="mback" id="mback"></div><div class="mbox">
<button class="mclose" id="mclose" aria-label="Đóng">✕</button><div id="mbody"></div></div></div>
<a class="zalo-float" data-track="click_zalo" href="{ZALO}" target="_blank" rel="noopener" aria-label="Chat Zalo với Vạn An Khang"><span class="zico">Z</span>Chat Zalo</a>
<script>window.PRODUCTS={json.dumps(P, ensure_ascii=False)};</script>
<script src="/assets/js/main.js" defer></script></body></html>"""
def card(p):
    cats = "|".join(p["categories"])
    return f"""<article class="card" data-cats="{esc(cats)}">
<div class="big">{p['code'][-2:]}</div>
<a href="/san-pham/{p['code'].lower()}/" aria-label="Chi tiết {p['code']} {esc(p['name'])}">
<img src="/assets/img/{p['images'][0]}" alt="{p['code']} {esc(p['name'])} — quách tiểu gốm sứ Vạn An Khang" loading="lazy"></a>
<p class="cat">{esc(' · '.join(p['categories']))}</p><h3>{esc(p['name'])}</h3>
<p class="price">{esc(p['price'])}</p>
<div class="row"><span class="code">{p['code']}</span><a class="go" href="/san-pham/{p['code'].lower()}/">Chi Tiết →</a></div>
<button class="quick" data-code="{p['code']}">XEM NHANH</button></article>"""
def filters():
    btns = [f'<button class="fbtn on" data-f="-1" aria-pressed="true">Tất Cả</button>']
    btns += [f'<button class="fbtn" data-f="{esc(c)}" aria-pressed="false">{esc(c)}</button>' for c in CATS]
    return '<div class="filters" id="filters">' + "".join(btns) + "</div>"
def write(path, content):
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content); print(path, len(content))
# ---------- trang chủ ----------
slides = [("Gốm Mộc","Đất đỏ<br><em>mộc mạc</em>","VAK-01"),("Gốm Vẽ Nhũ","Nhũ vàng<br><em>trên phù điêu</em>","VAK-04"),
("Gốm Dát Vàng","Vàng dát<br><em>rực rỡ</em>","VAK-10"),("Gốm Xanh Ngọc Lục Bảo","Xanh ngọc<br><em>lục bảo</em>","VAK-12")]
by = {p["code"]: p for p in P}
slide_html = "".join(f"""<div class="slide{' on' if i==0 else ''}"><div class="grid">
<div class="scopy"><p class="eyebrow">{c}</p>{'<h1>' if i==0 else '<h2 class="serif" style="font-size:clamp(44px,6vw,78px);line-height:1.05">'} {t} {'</h1>' if i==0 else '</h2>'}
<p class="scode"><b>{code}</b> · QUÁCH · TIỂU GỐM SỨ · GIÁ LIÊN HỆ</p>
<a class="btn" href="/bo-suu-tap/">Xem Bộ Sưu Tập</a>
<a class="btn btn-zalo" data-track="click_zalo" data-code="{code}" href="{ZALO}" target="_blank" rel="noopener">Chat Zalo</a></div>
<div class="simg"><img src="/assets/img/{by[code]['images'][0]}" alt="{c} {code} — quách tiểu gốm sứ Vạn An Khang" {'fetchpriority="high"' if i==0 else 'loading="lazy"'}></div></div>
<div class="snum">0{i+1}</div></div>""" for i,(c,t,code) in enumerate(slides))
type_img = ["vak-01-1.webp","vak-04-1.webp","vak-10-1.webp","vak-12-1.webp"]
types = "".join(f"""<button class="type reveal" data-cat="{esc(c)}"><div class="no">0{i+1}</div>
<img src="/assets/img/{type_img[i]}" alt="{esc(c)} — quách tiểu gốm sứ Vạn An Khang" loading="lazy"><h3>{esc(c)}</h3>
<p style="color:var(--mut);line-height:1.7;margin:8px 0">{esc(CAT_DESC[c])}</p>
<span>{sum(1 for p in P if c in p['categories'])} Bộ · Xem Ngay →</span></button>""" for i,c in enumerate(CATS))
pairs = [("Rồng Mạc Cổ","VAK-01","VAK-08"),("Song Linh","VAK-02","VAK-03"),("Tứ Linh Hội Tụ","VAK-05","VAK-04"),("Sen Vạn Thọ","VAK-07","VAK-06")]
cmp_btns = "".join(f'<button type="button" class="fbtn{" on" if i==1 else ""}" data-p="{i}" aria-pressed="{str(i==1).lower()}">{n}</button>' for i,(n,a,b) in enumerate(pairs))
def side(code, cat):
    p = by[code]
    return f'<div class="cside"><a href="/san-pham/{code.lower()}/"><img src="/assets/img/{p["images"][0]}" alt="{code} {cat}" loading="lazy"></a><h3>{cat}</h3><p>{code}</p></div>'
cmp_html = "".join(f'<div class="cmp-pair" data-pair="{i}" style="display:{"contents" if i==1 else "none"}">{side(a,"Gốm Mộc")}<div class="vs">vs</div>{side(b,"Gốm Vẽ Nhũ")}</div>' for i,(n,a,b) in enumerate(pairs))
strip = ("".join(f"<b>{c.upper()}</b><i>◆</i>" for c in CATS)) * 4
guide = """<section id="huongdan"><div class="wrap"><div class="shead reveal"><div>
<p class="eyebrow">Hướng Dẫn Chọn</p><h2>Chọn quách · tiểu<br><em>theo kích thước</em></h2></div>
<p>Đối chiếu kích thước và trọng lượng ghi ở từng bộ với nơi an nghỉ dự kiến. Thông số kèm sai số ±2cm, ±2kg theo tài liệu nhà sản xuất.</p></div>
<div class="prose reveal"><p>Quách lớn hơn tiểu: các bộ hiện có quách dài 62,5cm đến 69 cm, nặng 33 kg đến 42 kg; tiểu dài 51 cm đến 58 cm, nặng 20 kg. Gia đình nên đo trước vị trí đặt, lối đưa vào và trao đổi mã bộ qua Zalo hoặc điện thoại để được tư vấn đúng bộ. Giá liên hệ trực tiếp, không niêm yết trên website.</p>
<h2>Câu hỏi thường gặp</h2>
<p><b>Giá các bộ là bao nhiêu?</b> Giá liên hệ — chat Zalo hoặc gọi 0989474285, ghi mã bộ (VAK-01 → VAK-12) để nhận báo giá đúng bộ.</p>
<p><b>Đặt hàng thế nào?</b> Trao đổi qua Zalo/điện thoại, xác nhận bộ và thông tin giao nhận trực tiếp với công ty.</p>
<p><b>Giao hàng ra sao?</b> Cách đóng gói, vận chuyển và thời gian giao được trao đổi khi liên hệ, tùy địa điểm nhận.</p>
<h2>Dành cho đối tác</h2>
<p>Đài hỏa táng, dịch vụ tang lễ và nhà chùa lưu giữ có nhu cầu nguồn quách · tiểu gốm sứ, vui lòng liên hệ trực tiếp qua Zalo hoặc điện thoại để trao đổi riêng.</p></div>
</div></section>"""
schema_home = f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"LocalBusiness",
"name":"Cty TNHH Gốm Sứ Vạn An Khang","telephone":"{PHONE}","email":"{EMAIL}",
"address":{{"@type":"PostalAddress","streetAddress":"thôn 1 Giang Cao, xã Bát Tràng","addressLocality":"Hà Nội","addressCountry":"VN"}},
"url":"{SITE_URL}/"}}</script>"""
home = head("VẠN AN KHANG — Quách · Tiểu Gốm Sứ Bát Tràng",
 "Showroom quách tiểu gốm sứ Vạn An Khang, Bát Tràng. Gốm Mộc, Gốm Vẽ Nhũ, Gốm Dát Vàng, Gốm Xanh Ngọc Lục Bảo. Giá liên hệ qua Zalo, điện thoại.",
 "/", schema=schema_home) + HEADER + f"""
<div class="hero" id="top"><div class="ghost">VẠN AN KHANG</div>
<div class="wrap"><div class="slides" id="slides">{slide_html}</div>
<div class="hctl"><button class="arrow" id="prev" aria-label="Trước">←</button><button class="arrow" id="next" aria-label="Tiếp">→</button>
<div class="dots" id="dots">{''.join(f'<button class="dot{" on" if i==0 else ""}" data-i="{i}" aria-label="Slide {i+1}"></button>' for i in range(4))}</div>
<span class="hidx" id="hidx">01 / 04</span></div></div></div>
<div class="strip"><div id="strip">{strip}</div></div>
<section id="loai"><div class="wrap"><div class="shead reveal"><div><p class="eyebrow">Bốn Dòng Gốm</p>
<h2>Chọn theo<br><em>chất gốm</em></h2></div>
<p>Bốn dòng gốm của Vạn An Khang — từ đất đỏ mộc mạc tới dát vàng và xanh ngọc lục bảo. Chạm vào từng dòng để xem các bộ thuộc dòng đó.</p></div>
<div class="types" id="types">{types}</div></div></section>
<section id="bosuutap"><div class="wrap"><div class="shead reveal"><div><p class="eyebrow">Bộ Sưu Tập</p>
<h2>Mười hai bộ<br><em>quách · tiểu</em></h2></div>
<p>Mã VAK-01 đến VAK-12. Giá liên hệ qua Zalo, điện thoại. Thông số ghi nguyên văn tài liệu nhà sản xuất.</p></div>
{filters()}<div class="grid" id="grid">{''.join(card(p) for p in P)}</div></div></section>
<section id="sosanh"><div class="wrap"><div class="shead reveal"><div><p class="eyebrow">So Sánh</p>
<h2>Gốm Mộc<br><em>&amp; Gốm Vẽ Nhũ</em></h2></div>
<p>Cùng một mẫu, hai cách hoàn thiện bề mặt. Chọn mẫu để đối chiếu trực tiếp.</p></div>
<div class="cbtns" id="cbtns">{cmp_btns}</div><div class="cmp" id="cmp">{cmp_html}</div></div></section>
{guide}""" + FOOT
write("index.html", home)
# ---------- bộ sưu tập ----------
coll = head("Bộ Sưu Tập Quách · Tiểu Gốm Sứ — VẠN AN KHANG",
 "12 bộ quách tiểu gốm sứ Vạn An Khang mã VAK-01 đến VAK-12: Gốm Mộc, Gốm Vẽ Nhũ, Gốm Dát Vàng, Gốm Xanh Ngọc Lục Bảo. Giá liên hệ.",
 "/bo-suu-tap/") + HEADER + f"""
<section style="padding-top:130px"><div class="wrap"><div class="shead"><div><p class="eyebrow">Bộ Sưu Tập</p>
<h1 class="serif" style="font-size:clamp(40px,5.5vw,64px)">Mười hai bộ <em style="color:var(--red)">quách · tiểu</em></h1></div>
<p>Mã VAK-01 đến VAK-12. Giá liên hệ qua Zalo, điện thoại.</p></div>
{filters()}<div class="grid" id="grid">{''.join(card(p) for p in P)}</div></div></section>""" + FOOT
write("bo-suu-tap/index.html", coll)
# ---------- chi tiết từng mã ----------
for p in P:
    slug = p["code"].lower(); url = f"{SITE_URL}/san-pham/{slug}/"
    rel = [q for q in P if q["code"] != p["code"] and set(q["categories"]) & set(p["categories"])][:3]
    spec = "".join(f"<div><b>{esc(a)}</b><span>{esc(b)}</span></div>" for a, b in p["spec"])
    thumbs = "".join(f'<button class="{"on" if i==0 else ""}" data-src="/assets/img/{g}" aria-label="Ảnh {i+1} {p["code"]}"><img src="/assets/img/{g}" alt="Ảnh {i+1} {p['code']}"></button>' for i, g in enumerate(p["images"]))
    schema = f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Product",
"name":"{esc(p['name'])} {p['code']}","sku":"{p['code']}","category":"{esc(' · '.join(p['categories']))}",
"image":"{SITE_URL}/assets/img/{p['images'][0]}","url":"{url}",
"brand":{{"@type":"Brand","name":"VẠN AN KHANG"}}}}</script>"""
    page = head(f"{p['code']} {p['name']} — VẠN AN KHANG",
     f"{p['code']} {p['name']}, {' · '.join(p['categories'])}, quách tiểu gốm sứ Bát Tràng. Giá liên hệ qua Zalo, điện thoại {PHONE}.",
     f"/san-pham/{slug}/", img=p["images"][0], schema=schema, ogtype="product") + HEADER + f"""
<div class="wrap"><p class="crumb"><a href="/">Trang Chủ</a> / <a href="/bo-suu-tap/">Bộ Sưu Tập</a> / {p['code']}</p>
<div class="pgrid"><div><div class="pimg"><img id="pimg" src="/assets/img/{p['images'][0]}" alt="{p['code']} {esc(p['name'])} — quách tiểu gốm sứ Vạn An Khang"></div>
{f'<div class="thumbs">{thumbs}</div>' if len(p['images'])>1 else ''}</div>
<div><p class="mcat">{esc(' · '.join(p['categories']))}</p>
<h1 class="serif" style="font-size:clamp(34px,4.5vw,52px);line-height:1.12">{esc(p['name'])}</h1>
<p class="mcode">{p['code']}</p>
<p class="price" style="color:var(--red);font-weight:800;font-size:20px;margin:14px 0">{esc(p['price'])}</p>
{f'<div class="spec">{spec}</div>' if spec else '<p style="line-height:1.8;color:var(--mut)">Thông số chi tiết trao đổi khi liên hệ.</p>'}
<div class="modal-zalo-row" style="margin-top:20px">
<a class="btn btn-zalo" data-track="click_zalo" data-code="{p['code']}" href="{ZALO}" target="_blank" rel="noopener">Chat Zalo</a>
<a class="btn" data-track="click_call" data-code="{p['code']}" href="tel:{PHONE}">Gọi {PHONE}</a></div>
<div class="share"><a class="btn ghostb" href="https://zalo.me/share?url={url}" target="_blank" rel="noopener">Chia Sẻ Zalo</a>
<a class="btn ghostb" href="https://www.facebook.com/sharer/sharer.php?u={url}" target="_blank" rel="noopener">Chia Sẻ Facebook</a></div>
</div></div>
<section><div class="shead"><div><p class="eyebrow">Bộ Liên Quan</p><h2>Cùng dòng <em>gốm</em></h2></div></div>
<div class="grid">{''.join(card(q) for q in rel)}</div></section></div>""" + FOOT
    write(f"san-pham/{slug}/index.html", page)
# ---------- liên hệ / chính sách / 404 ----------
contact = head("Liên Hệ — VẠN AN KHANG", f"Liên hệ Vạn An Khang qua Zalo, điện thoại {PHONE}, email {EMAIL}. Giá liên hệ theo mã bộ VAK.",
 "/lien-he/") + HEADER + f"""<section style="padding-top:130px"><div class="wrap prose">
<p class="eyebrow">Liên Hệ</p><h1 class="serif" style="font-size:clamp(40px,5.5vw,64px)">Trao đổi với <em style="color:var(--red)">Vạn An Khang</em></h1>
<p>Giá liên hệ — ghi mã bộ quan tâm (VAK-01 → VAK-12) khi gọi, chat Zalo hoặc gửi email để được tư vấn đúng bộ. Đối tác đài hỏa táng, dịch vụ tang lễ, nhà chùa lưu giữ vui lòng liên hệ trực tiếp để trao đổi riêng.</p>
<p style="margin-top:18px"><a class="btn btn-zalo" data-track="click_zalo" href="{ZALO}" target="_blank" rel="noopener">Chat Zalo</a>
<a class="btn" data-track="click_call" href="tel:{PHONE}">Gọi {PHONE}</a>
<a class="btn ghostb" data-track="click_email" href="mailto:{EMAIL}">Gửi Email</a></p></div></section>""" + FOOT
write("lien-he/index.html", contact.replace(FOOT.split("<div class=\"modal\"")[0].split("<footer>")[0], ""))
policy = head("Chính Sách — VẠN AN KHANG", "Chính sách trao đổi, vận chuyển, đổi trả và bảo hành của Vạn An Khang — trao đổi cụ thể khi liên hệ.",
 "/chinh-sach/") + HEADER + """<section style="padding-top:130px"><div class="wrap prose">
<p class="eyebrow">Chính Sách</p><h1 class="serif" style="font-size:clamp(40px,5.5vw,64px)">Chính sách <em style="color:var(--red)">trao đổi</em></h1>
<h2>Giá và đặt hàng</h2><p>Website không niêm yết giá. Giá từng bộ được báo khi liên hệ qua Zalo hoặc điện thoại theo mã bộ. Việc đặt hàng được xác nhận trực tiếp giữa khách và công ty.</p>
<h2>Vận chuyển</h2><p>Cách đóng gói, phương thức vận chuyển, chi phí và thời gian giao được trao đổi khi liên hệ, tùy địa điểm nhận và bộ sản phẩm.</p>
<h2>Đổi trả và bảo hành</h2><p>Trường hợp sản phẩm nứt, vỡ hoặc sai bộ khi nhận, khách vui lòng liên hệ ngay qua Zalo hoặc điện thoại kèm hình ảnh để công ty trao đổi phương án xử lý cụ thể.</p>
<h2>Thông tin cá nhân</h2><p>Thông tin khách cung cấp khi liên hệ chỉ dùng để tư vấn và giao nhận, không chia sẻ cho bên thứ ba ngoài mục đích đó.</p>
</div></section>""" + FOOT
write("chinh-sach/index.html", policy)
nf = head("Không Tìm Thấy Trang — VẠN AN KHANG", "Trang không tồn tại. Về trang chủ Vạn An Khang xem bộ sưu tập quách tiểu gốm sứ.",
 "/404.html") + HEADER + """<section style="padding-top:160px;text-align:center"><div class="wrap">
<h1 class="serif" style="font-size:clamp(44px,7vw,84px)">404</h1>
<p style="margin:16px 0 24px;color:var(--mut)">Trang anh/chị tìm không còn ở đây.</p>
<a class="btn" href="/">Về Trang Chủ</a> <a class="btn ghostb" href="/bo-suu-tap/">Xem Bộ Sưu Tập</a>
</div></section>""" + FOOT
write("404.html", nf)
# favicon, sitemap, robots
write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#ffffff"/><text x="32" y="44" font-family="Georgia,serif" font-size="36" font-weight="700" fill="#96350f" text-anchor="middle">V</text></svg>')
urls = ["/", "/bo-suu-tap/", "/lien-he/", "/chinh-sach/"] + [f"/san-pham/{p['code'].lower()}/" for p in P]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"<url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
print("DONE", len(urls), "urls")
