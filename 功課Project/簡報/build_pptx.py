#!/usr/bin/env python3
"""Build the 手作社 presentation."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt
from lxml import etree

ROOT = Path(__file__).resolve().parent
UML = ROOT / "uml" / "png"
IMG = ROOT / "images"
OUT = ROOT / "手作社_簡報.pptx"

BG = RGBColor(0xFF, 0xF8, 0xF1)
INK = RGBColor(0x3B, 0x2A, 0x22)
ACCENT = RGBColor(0x8C, 0x4A, 0x32)
CREAM = RGBColor(0xF4, 0xE6, 0xD4)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
MUTED = RGBColor(0x6E, 0x56, 0x4A)

FONT = "PingFang TC"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def set_run_font(run, size, bold=False, color=INK, font=FONT):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font
    rpr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        node = rpr.find(qn(tag))
        if node is None:
            node = etree.SubElement(rpr, qn(tag))
        node.set("typeface", font)


def add_text(slide, text, left, top, width, height, size=20, bold=False, color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    try:
        tf._txBody.bodyPr.set("anchor", {MSO_ANCHOR.TOP: "t", MSO_ANCHOR.MIDDLE: "ctr", MSO_ANCHOR.BOTTOM: "b"}[anchor])
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    set_run_font(run, size, bold, color)
    return box


def add_bullets(slide, items, left, top, width, height, size=20, color=INK, spacing=8):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.level = 0
        p.space_after = Pt(spacing)
        run = p.add_run()
        run.text = "•  " + item
        set_run_font(run, size, False, color)
    return box


def fill_slide(slide, color=BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_bar(slide):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, Inches(0.12))
    shape.fill.solid()
    shape.fill.fore_color.rgb = ACCENT
    shape.line.fill.background()


def add_footer(slide, page, total=15):
    add_text(slide, "手作社  ·  Django 小組專題", Inches(0.45), Inches(7.12), Inches(8), Inches(0.28), 12, False, MUTED)
    add_text(slide, f"{page} / {total}", Inches(11.4), Inches(7.12), Inches(1.5), Inches(0.28), 12, False, MUTED, PP_ALIGN.RIGHT)


def add_title(slide, title, subtitle=None):
    add_bar(slide)
    add_text(slide, title, Inches(0.45), Inches(0.28), Inches(12.4), Inches(0.55), 30, True, ACCENT)
    if subtitle:
        add_text(slide, subtitle, Inches(0.45), Inches(0.82), Inches(12.4), Inches(0.36), 16, False, MUTED)


def add_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def fit_picture(slide, path, left, top, max_w, max_h):
    from PIL import Image

    with Image.open(path) as im:
        w, h = im.size
    scale = min(max_w / w, max_h / h)
    pic_w = int(w * scale)
    pic_h = int(h * scale)
    # center inside the box
    x = left + (max_w - pic_w) / 2
    y = top + (max_h - pic_h) / 2
    slide.shapes.add_picture(str(path), int(x), int(y), int(pic_w), int(pic_h))


def card(slide, left, top, width, height, title, body):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = CREAM
    shape.line.color.rgb = ACCENT
    add_text(slide, title, left + Inches(0.18), top + Inches(0.12), width - Inches(0.3), Inches(0.38), 18, True, ACCENT)
    add_text(slide, body, left + Inches(0.18), top + Inches(0.52), width - Inches(0.3), height - Inches(0.64), 15, False, INK)


def build():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    sld_sz = prs.element.find(qn("p:sldSz"))
    if sld_sz is not None:
        sld_sz.set("type", "screen16x9")
    blank = prs.slide_layouts[6]

    # 1 cover
    s = prs.slides.add_slide(blank)
    fill_slide(s, ACCENT)
    add_text(s, "手作社", Inches(0.7), Inches(1.7), Inches(7.2), Inches(1.0), 54, True, WHITE)
    add_text(s, "社區手作興趣班與學員成品平台", Inches(0.7), Inches(2.8), Inches(7.2), Inches(0.5), 24, False, CREAM)
    add_text(s, "Django 小組專題簡報", Inches(0.7), Inches(3.5), Inches(7.2), Inches(0.4), 18, False, WHITE)
    add_text(s, "請改成組員姓名", Inches(0.7), Inches(5.5), Inches(7.2), Inches(0.4), 18, False, CREAM)
    add_text(s, "2026 年 12 月", Inches(0.7), Inches(6.0), Inches(7.2), Inches(0.35), 16, False, CREAM)
    s.shapes.add_picture(str(IMG / "craft_cny.jpg"), Inches(8.3), Inches(1.15), Inches(4.4), Inches(5.2))
    add_notes(s, "開場：介紹網站名稱、主題，同埋三位組員。講明今日會示範網站，並用 UML 解釋系統。")

    # 2 background
    s = prs.slides.add_slide(blank)
    fill_slide(s)
    add_title(s, "背景", "社區手作班同成品，而家多數仍靠即時通訊同表格處理")
    add_bullets(
        s,
        [
            "學員要睇課程資料、名額，同埋自己有冇報名成功。",
            "導師同機構要集中管理開班資料。",
            "學員成品有兩類：可以購買的售賣品，同埋只作展示的分享作品。",
            "付款跟香港習慣，使用轉數快，再由管理員確認收款。",
        ],
        Inches(0.55),
        Inches(1.5),
        Inches(7.4),
        Inches(4.8),
        20,
        spacing=14,
    )
    s.shapes.add_picture(str(IMG / "craft_workshop.jpg"), Inches(8.2), Inches(1.55), Inches(4.6), Inches(4.9))
    add_footer(s, 2)
    add_notes(s, "用一兩句講問題：報名同賣成品如果分散處理，資料容易亂。網站將課程、報名、成品同訂單放埋一齊。")

    # 3 goals
    s = prs.slides.add_slide(blank)
    fill_slide(s)
    add_title(s, "系統目標")
    card(s, Inches(0.5), Inches(1.85), Inches(3.9), Inches(3.3), "公開瀏覽", "未登入都可以睇首頁、課程、最新消息、參加組織、成品售賣同分享，亦可以先將售賣品加入購物車。")
    card(s, Inches(4.7), Inches(1.85), Inches(3.9), Inches(3.3), "會員操作", "登入後可以報名、取消報名、查看用戶中心的報名同訂單，並為購物車結帳。")
    card(s, Inches(8.9), Inches(1.85), Inches(3.9), Inches(3.3), "後台管理", "管理員可以新增、修改、上架或下架課程同商品。收到轉數快之後，再確認訂單。")
    add_footer(s, 3)
    add_notes(s, "強調三層：訪客睇、學員做、管理員管。")

    # 4 pages
    s = prs.slides.add_slide(blank)
    fill_slide(s)
    add_title(s, "網站頁面", "作業計 12 頁；參加組織可以另外示範")
    pages = [
        ("1", "首頁"),
        ("2", "註冊"),
        ("3", "登入"),
        ("4", "課程列表"),
        ("5", "課程詳情"),
        ("6", "用戶中心"),
        ("7", "管理後台"),
        ("8", "學員成品售賣"),
        ("9", "學員成品分享"),
        ("10", "購物車"),
        ("11", "付款頁"),
        ("12", "最新消息"),
        ("13", "參加組織"),
    ]
    for i, (num, name) in enumerate(pages):
        col = i % 4
        row = i // 4
        left = Inches(0.5 + col * 3.2)
        top = Inches(1.55 + row * 1.25)
        shape = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(3.0), Inches(1.05))
        shape.fill.solid()
        shape.fill.fore_color.rgb = CREAM
        shape.line.color.rgb = ACCENT
        add_text(s, num, left + Inches(0.15), top + Inches(0.28), Inches(0.5), Inches(0.45), 20, True, ACCENT)
        add_text(s, name, left + Inches(0.7), top + Inches(0.3), Inches(2.1), Inches(0.45), 18, True, INK)
    add_footer(s, 4)
    add_notes(s, "如果老師問有幾多頁，講 12 頁：首頁、註冊、登入、課程列表、課程詳情、用戶中心、管理後台、學員成品售賣、學員成品分享、購物車、付款頁、最新消息。參加組織可以另外示範，但唔好計入呢 12 頁。Navbar 同 footer 係共用元件。")

    # 5 division
    s = prs.slides.add_slide(blank)
    fill_slide(s)
    add_title(s, "分工", "請改成真實組員姓名")
    card(s, Inches(0.5), Inches(1.85), Inches(4.0), Inches(3.4), "組員 A", "首頁、課程列表、課程詳情、用戶中心、管理後台、學員成品售賣、學員成品分享、購物車、付款頁、最新消息。")
    card(s, Inches(4.7), Inches(1.85), Inches(4.0), Inches(3.4), "組員 B", "註冊、登入、導覽列、頁尾。")
    card(s, Inches(8.9), Inches(1.85), Inches(4.0), Inches(3.4), "組員 C", "請改成真實姓名。如果尚未交出成品，不要寫成已經完成。")
    add_footer(s, 5)
    add_notes(s, "講分工時只講已完成的頁。唔好將未完成功能講成已經做好。")

    # 6-11 UML
    uml_slides = [
        (6, "用例圖", "邊個角色可以使用邊啲功能", UML / "01_use_case.png", "訪客可以瀏覽同用購物車。報名、用戶中心、結帳同後台管理都要先登入。"),
        (7, "類別圖：帳戶與課程", "角色分為學生、導師、管理員", UML / "02_class_course.png", "一個課程屬於一個機構，可以有一位導師。學員報名後產生 Enrollment。最新消息 News 獨立存放，沒有連到課程。"),
        (8, "類別圖：商品與訂單", "售賣、分享、訂單同付款紀錄", UML / "02_class_shop.png", "Product 用 listing_type 分開售賣同分享。購物車先存在 session，登入結帳後先寫入 Order。"),
        (9, "序列圖：報名興趣班", "由打開課程詳情，到用戶中心見到報名", UML / "03_sequence_enroll.png", "未登入會先去登入頁。已取消的報名再報，系統會重新啟用同一筆紀錄。取消報名會把狀態改成已取消。"),
        (10, "序列圖：購物車及轉數快", "由加入購物車，到管理員確認收款", UML / "04_sequence_pay.png", "未登入都可以加入購物車。結帳先要登入。付款按鈕會打開恆生網上理財，金額同收款資料要自己輸入。管理員其後確認收款。"),
    ]
    for page, title, subtitle, image, note in uml_slides:
        s = prs.slides.add_slide(blank)
        fill_slide(s)
        add_title(s, title, subtitle)
        fit_picture(s, image, Inches(0.25), Inches(1.15), Inches(12.85), Inches(5.85))
        add_footer(s, page)
        add_notes(s, note)

    # 11 architecture, diagram beside the explanation so the boxes stay readable
    s = prs.slides.add_slide(blank)
    fill_slide(s)
    add_title(s, "系統架構圖", "瀏覽器、Django、PostgreSQL 如何合作")
    add_bullets(
        s,
        [
            "使用者用瀏覽器打開網站。",
            "Django 依 URLs 交給 Views。",
            "Views 讀寫 Models。",
            "Templates 把頁面交回瀏覽器。",
            "資料存在 PostgreSQL。",
            "付款時另開恆生網上理財。",
            "Admin 後台直接管理 Models。",
        ],
        Inches(0.45),
        Inches(1.4),
        Inches(5.3),
        Inches(5.4),
        18,
        spacing=8,
    )
    fit_picture(s, UML / "05_architecture.png", Inches(5.7), Inches(1.25), Inches(7.2), Inches(5.7))
    add_footer(s, 11)
    add_notes(s, "使用者經瀏覽器進入 Django。Views 讀 Models，Templates 回傳頁面。資料存在 PostgreSQL。真正過數在銀行完成。")

    # 12 demo
    s = prs.slides.add_slide(blank)
    fill_slide(s)
    add_title(s, "示範流程", "本機網址：http://127.0.0.1:8002/")
    add_bullets(
        s,
        [
            "打開首頁，再進入課程列表同課程詳情。",
            "登入後報名，到用戶中心確認報名時間。",
            "打開學員成品售賣，加入購物車。",
            "登入後結帳，付款頁會顯示訂單同轉數快資料。",
            "打開學員成品分享，說明分享作品不需要價錢。",
            "最後打開管理後台，展示課程同商品管理。",
        ],
        Inches(0.55),
        Inches(1.5),
        Inches(7.6),
        Inches(5.2),
        20,
        spacing=12,
    )
    s.shapes.add_picture(str(IMG / "craft_making.jpg"), Inches(8.4), Inches(1.6), Inches(4.4), Inches(4.8))
    add_footer(s, 12)
    add_notes(s, "示範前先開好 runserver 8002。每一步只講畫面見到的結果。")

    # 13 CRUD
    s = prs.slides.add_slide(blank)
    fill_slide(s)
    add_title(s, "CRUD 對照", "網站入面資料可以新增、查看、修改、取消或下架")
    rows = [
        ("資料", "新增", "查看", "修改 / 取消"),
        ("課程", "後台新增課程", "課程列表、詳情", "後台修改或下架"),
        ("報名", "學員報名", "用戶中心", "取消報名"),
        ("商品", "後台上架商品", "售賣頁、分享頁", "後台修改或下架"),
        ("訂單", "結帳建立訂單", "付款頁", "管理員確認付款"),
        ("消息", "後台新增消息", "最新消息頁", "後台修改或下架"),
    ]
    table_shape = s.shapes.add_table(len(rows), 4, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.2))
    table = table_shape.table
    table.columns[0].width = Inches(2.0)
    table.columns[1].width = Inches(3.3)
    table.columns[2].width = Inches(3.5)
    table.columns[3].width = Inches(3.5)
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            cell = table.cell(r, c)
            cell.text = ""
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run = p.add_run()
            run.text = value
            set_run_font(run, 16, r == 0 or c == 0, WHITE if r == 0 else INK)
            cell.fill.solid()
            cell.fill.fore_color.rgb = ACCENT if r == 0 else (CREAM if r % 2 else WHITE)
    add_footer(s, 13)
    add_notes(s, "如果老師問 CRUD，就指住呢張表講課程、報名、商品、訂單。")

    # 14 fixes
    s = prs.slides.add_slide(blank)
    fill_slide(s)
    add_title(s, "製作時處理過的問題")
    add_bullets(
        s,
        [
            "最新消息同商品頁改為未登入都可以瀏覽。",
            "購物車改為未登入都可以加入，結帳時先要求登入。",
            "商品分成學員成品售賣同學員成品分享。",
            "分享作品可以不填價錢。",
            "已取消的課程再報名，系統會沿用同一筆報名紀錄。",
            "付款頁集中顯示訂單編號、金額同轉數快資料，付款掣會打開恆生理財。",
        ],
        Inches(0.6),
        Inches(1.5),
        Inches(12.0),
        Inches(5.2),
        20,
        spacing=12,
    )
    add_footer(s, 14)
    add_notes(s, "揀兩三項你自己改過的講。例如未登入都可以睇商品同用購物車，或者付款頁會顯示訂單編號。")

    # 15 close
    s = prs.slides.add_slide(blank)
    fill_slide(s, ACCENT)
    add_text(s, "總結", Inches(0.7), Inches(1.6), Inches(12), Inches(0.7), 36, True, WHITE)
    add_text(
        s,
        "手作社將興趣班報名、學員成品同轉數快付款放在同一個網站。\n訪客可以先瀏覽，學員登入後完成報名同結帳，管理員負責確認資料。",
        Inches(0.7),
        Inches(2.6),
        Inches(12),
        Inches(1.4),
        22,
        False,
        CREAM,
    )
    add_text(s, "多謝。歡迎提問。", Inches(0.7), Inches(4.6), Inches(12), Inches(0.6), 28, True, WHITE)
    add_text(s, "示範網址  http://127.0.0.1:8002/", Inches(0.7), Inches(5.5), Inches(12), Inches(0.4), 18, False, CREAM)
    add_notes(s, "收結後停一停，等老師提問。如果問 UML，就返去用例圖或者類別圖。")

    prs.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
