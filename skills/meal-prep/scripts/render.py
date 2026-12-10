"""Renders the final plan (the JSON of `meal-prep.mjs final`) as a PDF and an HTML preview.

Usage: python render.py <result.json> <output_dir>
Writes <stem>-<startDate>.pdf and .html to <output_dir> and prints their paths as JSON.
Every number and every fixed text comes from the JSON, in the plan's language; this script
computes and translates nothing.
"""
import html
import json
import os
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
INK, MUTED, LINE, ACCENT = "#1f2421", "#5c635e", "#d9ddd8", "#2f6b4f"


def esc(value):
    return html.escape(str(value))


def cap(text):
    return text[:1].upper() + text[1:]


def fonts():
    pdfmetrics.registerFont(TTFont("PL", os.path.join(ASSETS, "DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("PL-B", os.path.join(ASSETS, "DejaVuSans-Bold.ttf")))
    pdfmetrics.registerFontFamily("PL", normal="PL", bold="PL-B", italic="PL", boldItalic="PL-B")


def styles():
    def style(name, size, leading, font="PL", color=INK, **extra):
        return ParagraphStyle(name, fontName=font, fontSize=size, leading=leading,
                              textColor=colors.HexColor(color), alignment=TA_LEFT, **extra)

    return {
        "title": style("title", 20, 24, "PL-B"),
        "h2": style("h2", 14, 18, "PL-B", spaceBefore=6, spaceAfter=4),
        "h3": style("h3", 11.5, 15, "PL-B", spaceAfter=2),
        "body": style("body", 10, 14),
        "muted": style("muted", 9, 12, color=MUTED),
    }


def table(rows, widths, header=True):
    t = Table(rows, colWidths=widths, hAlign="LEFT")
    style = [
        ("FONT", (0, 0), (-1, -1), "PL", 9.5),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor(INK)),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor(LINE)),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("ALIGN", (-1, 0), (-1, -1), "RIGHT"),
    ]
    if header:
        style += [("FONT", (0, 0), (-1, 0), "PL-B", 9.5), ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor(MUTED))]
    t.setStyle(TableStyle(style))
    return t


def pdf(result, path):
    fonts()
    s = styles()
    L = result["labels"]
    story = [Paragraph(esc(L["title"]), s["title"]), Paragraph(esc(result["subtitle"]), s["muted"]), Spacer(1, 6 * mm)]
    for note in result["warnings"] + result["errors"]:
        story.append(Paragraph(f"<b>{esc(L['note'])}:</b> {esc(note)}", s["body"]))

    story.append(Paragraph(esc(L["nutrition"]), s["h2"]))
    rows = [["", L["average"], L["target"]]] + [list(r) for r in result["nutrition"]["rows"]]
    nut = table(rows, [70 * mm, 40 * mm, 40 * mm])
    nut.setStyle(TableStyle([("ALIGN", (1, 0), (-1, -1), "RIGHT")]))
    story += [nut, Spacer(1, 4 * mm)]

    story.append(Paragraph(esc(L["planByDay"]), s["h2"]))
    for day in result["days"]:
        rows = [[cap(m["slotLabel"]), Paragraph(esc(m["name"]), s["body"]), f"{m['kcal']} kcal"] for m in day["meals"]]
        rows.append(["", Paragraph(f"<b>{esc(L['total'])}</b>", s["body"]), f"{day['kcal']} kcal"])
        story.append(KeepTogether([Paragraph(esc(cap(day["label"])), s["h3"]),
                                   table(rows, [38 * mm, 105 * mm, 27 * mm], header=False),
                                   Paragraph(esc(day["nutritionLine"]), s["muted"]), Spacer(1, 4 * mm)]))

    story += [PageBreak(), Paragraph(esc(L["recipes"]), s["h2"]), Paragraph(esc(L["gramsNote"]), s["muted"]), Spacer(1, 3 * mm)]
    for r in result["recipes"]:
        rows = [[L["ingredient"], L["amount"]]] + [[Paragraph(esc(i["label"]), s["body"]), f"{i['grams']} g"] for i in r["ingredients"]]
        steps = [Paragraph(f"{n}. {esc(text)}", s["body"]) for n, text in enumerate(r["steps"], 1)]
        story.append(KeepTogether([
            Paragraph(esc(r["name"]), s["h3"]), Paragraph(esc(r["meta"]), s["muted"]),
            Paragraph(esc(f"{r['nutritionLine']} ({L['perPortion']})"), s["muted"]),
            Spacer(1, 2 * mm), table(rows, [120 * mm, 30 * mm]), Spacer(1, 2 * mm), *steps, Spacer(1, 6 * mm),
        ]))

    story += [PageBreak(), Paragraph(esc(L["shopping"]), s["h2"]), Paragraph(esc(L["shoppingNote"]), s["muted"]), Spacer(1, 3 * mm)]
    rows = [["", L["product"], L["amount"]]] + [["☐", Paragraph(esc(i["label"]), s["body"]), i["amount"]] for i in result["shopping"]]
    story.append(table(rows, [8 * mm, 120 * mm, 30 * mm]))
    story += [Spacer(1, 8 * mm)] + [Paragraph(esc(n), s["muted"]) for n in result["notes"]]

    def footer(canvas, doc):
        canvas.setFont("PL", 8)
        canvas.setFillColor(colors.HexColor(MUTED))
        canvas.drawString(18 * mm, 10 * mm, L["footer"])
        canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, str(doc.page))

    SimpleDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm,
                      bottomMargin=18 * mm, title=L["title"]).build(story, onFirstPage=footer, onLaterPages=footer)


def preview(result, path):
    L = result["labels"]
    nutrition = (f"<table class=nut><tr><th></th><th>{esc(L['average'])}</th><th>{esc(L['target'])}</th></tr>"
                 + "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in result["nutrition"]["rows"])
                 + "</table>")
    days = "".join(
        f"<section class=day><h3>{esc(cap(d['label']))}<span>{d['kcal']} kcal</span></h3><ul>"
        + "".join(f"<li><span class=slot>{esc(m['slotLabel'])}</span>{esc(m['name'])}<span class=kcal>{m['kcal']} kcal</span></li>" for m in d["meals"])
        + f"</ul><p class=sub>{esc(d['nutritionLine'])}</p></section>"
        for d in result["days"])
    recipes = "".join(
        f"<details><summary>{esc(r['name'])}<span>{r['kcal']} kcal · {r['timeMin']} min</span></summary>"
        + f"<p class=sub>{esc(r['nutritionLine'])} ({esc(L['perPortion'])})</p><table>"
        + "".join(f"<tr><td>{esc(i['label'])}</td><td>{i['grams']} g</td></tr>" for i in r["ingredients"])
        + "</table><ol>" + "".join(f"<li>{esc(t)}</li>" for t in r["steps"]) + "</ol></details>"
        for r in result["recipes"])
    shopping = "".join(f"<li><label><input type=checkbox> {esc(i['label'])}</label><span>{esc(i['amount'])}</span></li>" for i in result["shopping"])
    alerts = "".join(f"<p class=alert>{esc(n)}</p>" for n in result["warnings"] + result["errors"])
    notes = "".join(f"<p class=note>{esc(n)}</p>" for n in result["notes"])
    page = f"""<!DOCTYPE html><html lang="{esc(L['lang'])}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(L['title'])}</title><style>
:root{{--ink:{INK};--muted:{MUTED};--line:{LINE};--accent:{ACCENT};--bg:#fbfbf8}}
@media (prefers-color-scheme:dark){{:root{{--ink:#e8ebe7;--muted:#a3aba5;--line:#3a403c;--accent:#7fc4a0;--bg:#161917}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif}}
main{{max-width:44rem;margin:0 auto;padding:1.5rem 1rem 3rem}}h1{{font-size:1.6rem;margin:0}}h2{{font-size:1.15rem;margin:2rem 0 .5rem}}
.sub,.note{{color:var(--muted);font-size:.9rem}}.alert{{border-left:3px solid #c0742b;padding:.25rem .75rem}}
.day h3,summary{{display:flex;justify-content:space-between;gap:1rem;font-size:1rem;margin:1rem 0 .25rem}}
.day h3 span,summary span,.kcal{{color:var(--muted);font-weight:400;font-variant-numeric:tabular-nums}}
ul{{list-style:none;margin:0;padding:0}}li{{display:flex;gap:.75rem;padding:.35rem 0;border-bottom:1px solid var(--line)}}
.slot{{color:var(--muted);min-width:8.5rem}}.kcal,li>span:last-child{{margin-left:auto;white-space:nowrap}}
details{{border-bottom:1px solid var(--line);padding:.25rem 0}}summary{{cursor:pointer;font-weight:600}}
table{{border-collapse:collapse;margin:.5rem 0}}td{{padding:.15rem 1.5rem .15rem 0}}td:last-child{{text-align:right;font-variant-numeric:tabular-nums}}
ol{{padding-left:1.25rem}}.nut td,.nut th{{padding:.2rem 1.25rem .2rem 0;text-align:right;font-variant-numeric:tabular-nums}}.nut td:first-child{{text-align:left}}.nut th{{color:var(--muted);font-weight:600}}input{{accent-color:var(--accent)}}
</style></head><body><main>
<h1>{esc(L['title'])}</h1><p class=sub>{esc(result['subtitle'])}</p>
{alerts}<h2>{esc(L['nutrition'])}</h2>{nutrition}<h2>{esc(L['planByDay'])}</h2>{days}<h2>{esc(L['recipes'])}</h2><p class=sub>{esc(L['gramsShort'])}</p>{recipes}
<h2>{esc(L['shopping'])}</h2><ul>{shopping}</ul>{notes}</main></body></html>"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python render.py <result.json> <output_dir>")
    with open(sys.argv[1], encoding="utf-8") as f:
        result = json.load(f)
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    stem = f"{result['labels']['fileStem']}-{result['startDate']}"
    pdf_path, html_path = os.path.join(out, stem + ".pdf"), os.path.join(out, stem + ".html")
    pdf(result, pdf_path)
    preview(result, html_path)
    print(json.dumps({"pdf": pdf_path, "html": html_path}, ensure_ascii=False))


if __name__ == "__main__":
    main()
