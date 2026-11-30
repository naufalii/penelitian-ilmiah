#!/usr/bin/env python3
"""
Skrip Ekspor Naskah Penulisan Ilmiah (.md -> .docx) — Branch revisi/bab-1-3
Menghasilkan 4 berkas per bab + 1 berkas gabungan utuh di ./hasil_docx_revisi/
dengan tata letak standar kampus (A4, margin 4-4-3-3 cm, Times New Roman 12 pt,
spasi 1,5, tabel fixed-width 7938 dxa, kotak SQL Consolas 9 pt, persamaan OMML
native Microsoft Word, 3 gambar tertanam, dan Hanging Indent 1,27 cm Daftar Pustaka).
"""

import os
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

# ---------------------------------------------------------------------------
# Konstanta Tata Letak Kampus (sesuai arsip hasil_docx/)
# ---------------------------------------------------------------------------
BODY_WIDTH_DXA = 7938  # 14,0 cm (A4 21 cm - kiri 4 cm - kanan 3 cm)
OUT_DIR = "hasil_docx_revisi"

IMAGE_CONFIG = {
    "image/2.3.jpg": {"width_cm": 13.5},
    "image/2.4.jpg": {"width_cm": 13.5},
    "image/3.2.jpg": {"width_cm": 10.5},
}

# Namespace OMML untuk persamaan native Microsoft Word
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


# ---------------------------------------------------------------------------
# Helper XML OMML (Native Word Equation Builder)
# ---------------------------------------------------------------------------
def _m_r(text, italic=True, size_half_pt=22):
    """Buat run matematika OMML <m:r> (Cambria Math)."""
    style_xml = "" if italic else '<m:rPr><m:nor/></m:rPr>'
    w_rpr = (
        f'<w:rPr>'
        f'<w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math" w:cs="Cambria Math"/>'
        f'<w:sz w:val="{size_half_pt}"/><w:szCs w:val="{size_half_pt}"/>'
        f'</w:rPr>'
    )
    safe = (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )
    return f'<m:r>{style_xml}{w_rpr}<m:t xml:space="preserve">{safe}</m:t></m:r>'


def _m_bar(var="x", size_half_pt=22):
    """Overbar (x-bar) native OMML <m:acc>."""
    return (
        f'<m:acc>'
        f'<m:accPr><m:chr m:val="\u0304"/></m:accPr>'
        f'<m:e>{_m_r(var, italic=True, size_half_pt=size_half_pt)}</m:e>'
        f'</m:acc>'
    )


def _m_sub(base_xml, sub_xml):
    return f'<m:sSub><m:e>{base_xml}</m:e><m:sub>{sub_xml}</m:sub></m:sSub>'


def _m_sup(base_xml, sup_xml):
    return f'<m:sSup><m:e>{base_xml}</m:e><m:sup>{sup_xml}</m:sup></m:sSup>'


def _m_frac(num_xml, den_xml):
    return f'<m:f><m:num>{num_xml}</m:num><m:den>{den_xml}</m:den></m:f>'


def _m_rad(inner_xml):
    return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{inner_xml}</m:e></m:rad>'


def _m_sum(sub_xml, sup_xml, body_xml):
    return (
        f'<m:nary>'
        f'<m:naryPr><m:chr m:val="\u2211"/><m:limLoc m:val="undOvr"/></m:naryPr>'
        f'<m:sub>{sub_xml}</m:sub>'
        f'<m:sup>{sup_xml}</m:sup>'
        f'<m:e>{body_xml}</m:e>'
        f'</m:nary>'
    )


def _m_paren(inner_xml):
    return f'<m:d><m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr><m:e>{inner_xml}</m:e></m:d>'


def build_omml_display(latex_body):
    """Konversi 6 persamaan display Bab 3.3.6 menjadi native Word <m:oMathPara>."""
    s = latex_body.strip()
    if r"\bar{x} = \frac{1}{m}" in s:
        inner = (
            _m_bar("x")
            + _m_r(" = ", italic=False)
            + _m_frac(_m_r("1", italic=False), _m_r("m"))
            + _m_sum(
                _m_r("k") + _m_r("=", italic=False) + _m_r("1", italic=False),
                _m_r("m"),
                _m_sub(_m_r("t"), _m_r("k")),
            )
        )
    elif r"s = \sqrt{" in s:
        inner = (
            _m_r("s")
            + _m_r(" = ", italic=False)
            + _m_rad(
                _m_frac(
                    _m_r("1", italic=False),
                    _m_r("m") + _m_r(" \u2212 ", italic=False) + _m_r("1", italic=False),
                )
                + _m_sum(
                    _m_r("k") + _m_r("=", italic=False) + _m_r("1", italic=False),
                    _m_r("m"),
                    _m_sup(
                        _m_paren(
                            _m_sub(_m_r("t"), _m_r("k"))
                            + _m_r(" \u2212 ", italic=False)
                            + _m_bar("x")
                        ),
                        _m_r("2", italic=False),
                    ),
                )
            )
        )
    elif r"Penurunan Waktu" in s:
        x_dasar = _m_sub(_m_bar("x"), _m_r("dasar", italic=False))
        x_pemb = _m_sub(_m_bar("x"), _m_r("pembanding", italic=False))
        inner = (
            _m_r("Penurunan Waktu (%)", italic=False)
            + _m_r(" = ", italic=False)
            + _m_frac(x_dasar + _m_r(" \u2212 ", italic=False) + x_pemb, x_dasar)
            + _m_r(" \u00d7 100%", italic=False)
        )
    elif r"\text{Speedup}" in s:
        x_dasar = _m_sub(_m_bar("x"), _m_r("dasar", italic=False))
        x_pemb = _m_sub(_m_bar("x"), _m_r("pembanding", italic=False))
        inner = _m_r("Speedup", italic=False) + _m_r(" = ", italic=False) + _m_frac(x_dasar, x_pemb)
    elif r"Penghematan Ruang" in s:
        s_bt = _m_sub(_m_r("S"), _m_r("B-Tree", italic=False))
        s_hs = _m_sub(_m_r("S"), _m_r("Hash", italic=False))
        inner = (
            _m_r("Penghematan Ruang (%)", italic=False)
            + _m_r(" = ", italic=False)
            + _m_frac(s_bt + _m_r(" \u2212 ", italic=False) + s_hs, s_bt)
            + _m_r(" \u00d7 100%", italic=False)
        )
    elif r"Rasio Ukuran Indeks" in s:
        s_idx = _m_sub(_m_r("S"), _m_r("indeks", italic=False))
        s_tbl = _m_sub(_m_r("S"), _m_r("tabel", italic=False))
        inner = (
            _m_r("Rasio Ukuran Indeks (%)", italic=False)
            + _m_r(" = ", italic=False)
            + _m_frac(s_idx, s_tbl)
            + _m_r(" \u00d7 100%", italic=False)
        )
    else:
        raise ValueError(f"Persamaan display tidak dikenali: {s}")

    xml = (
        f'<m:oMathPara xmlns:m="{M_NS}" xmlns:w="{W_NS}">'
        f'<m:oMath>{inner}</m:oMath>'
        f'</m:oMathPara>'
    )
    return parse_xml(xml)


def build_omml_inline_xbar(size_half_pt=24):
    """Inline OMML x-bar agar garis atas x tampil rapi di Word."""
    xml = f'<m:oMath xmlns:m="{M_NS}" xmlns:w="{W_NS}">{_m_bar("x", size_half_pt=size_half_pt)}</m:oMath>'
    return parse_xml(xml)


# ---------------------------------------------------------------------------
# Helper Dokumen & Gaya Dasar
# ---------------------------------------------------------------------------
def init_document():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(4.0)
    sec.left_margin = Cm(4.0)
    sec.bottom_margin = Cm(3.0)
    sec.right_margin = Cm(3.0)
    sec.header_distance = Cm(1.27)
    sec.footer_distance = Cm(1.27)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), "Times New Roman")

    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    return doc


def set_p_spacing(p, before_dxa=None, after_dxa=None, line_dxa=None):
    pPr = p._p.get_or_add_pPr()
    sp = pPr.find(qn("w:spacing"))
    if sp is None:
        sp = OxmlElement("w:spacing")
        pPr.append(sp)
    if before_dxa is not None:
        sp.set(qn("w:before"), str(before_dxa))
    if after_dxa is not None:
        sp.set(qn("w:after"), str(after_dxa))
    if line_dxa is not None:
        sp.set(qn("w:line"), str(line_dxa))
        sp.set(qn("w:lineRule"), "auto")


def set_p_indent(p, left_dxa=None, hanging_dxa=None, first_line_dxa=None):
    pPr = p._p.get_or_add_pPr()
    ind = pPr.find(qn("w:ind"))
    if ind is None:
        ind = OxmlElement("w:ind")
        pPr.append(ind)
    if left_dxa is not None:
        ind.set(qn("w:left"), str(left_dxa))
    if hanging_dxa is not None:
        ind.set(qn("w:hanging"), str(hanging_dxa))
    if first_line_dxa is not None:
        ind.set(qn("w:firstLine"), str(first_line_dxa))


def add_run_styled(p, text, bold=False, italic=False, code=False, size_pt=None, sub=False, sup=False):
    r = p.add_run(text)
    if bold:
        r.bold = True
    if italic:
        r.italic = True
    if sub:
        r.font.subscript = True
    if sup:
        r.font.superscript = True
    if code:
        r.font.name = "Consolas"
        rpr = r._r.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.insert(0, rf)
        rf.set(qn("w:ascii"), "Consolas")
        rf.set(qn("w:hAnsi"), "Consolas")
        rf.set(qn("w:cs"), "Consolas")
        r.font.size = Pt(size_pt if size_pt is not None else 10.5)
    elif size_pt is not None:
        r.font.size = Pt(size_pt)
    return r


def render_inline_math(p, expr, base_bold=False, size_pt=None):
    """Render ekspresi inline LaTeX ($...$) ke format tipografi Word / OMML yang bersih."""
    e = expr.strip()
    if e == r"O(\log n)":
        add_run_styled(p, "O", bold=base_bold, italic=True, size_pt=size_pt)
        add_run_styled(p, "(log ", bold=base_bold, italic=False, size_pt=size_pt)
        add_run_styled(p, "n", bold=base_bold, italic=True, size_pt=size_pt)
        add_run_styled(p, ")", bold=base_bold, italic=False, size_pt=size_pt)
    elif e == "O(1)":
        add_run_styled(p, "O", bold=base_bold, italic=True, size_pt=size_pt)
        add_run_styled(p, "(1)", bold=base_bold, italic=False, size_pt=size_pt)
    elif e == r"\bar{x}":
        hp = int((size_pt if size_pt is not None else 12) * 2)
        p._p.append(build_omml_inline_xbar(size_half_pt=hp))
    elif e in ("N", "s", "k", "m"):
        add_run_styled(p, e, bold=base_bold, italic=True, size_pt=size_pt)
    elif e == "m = 25":
        add_run_styled(p, "m", bold=base_bold, italic=True, size_pt=size_pt)
        add_run_styled(p, " = 25", bold=base_bold, italic=False, size_pt=size_pt)
    elif e == "t_k":
        add_run_styled(p, "t", bold=base_bold, italic=True, size_pt=size_pt)
        add_run_styled(p, "k", bold=base_bold, italic=True, size_pt=size_pt, sub=True)
    elif e == r"5 \text{ kunci} \times 5 \text{ pengulangan} = 25":
        add_run_styled(p, "5 kunci \u00d7 5 pengulangan = 25", bold=base_bold, size_pt=size_pt)
    elif e == r"5 \text{ kunci sampel} \times 5 \text{ pengulangan}":
        add_run_styled(p, "5 kunci sampel \u00d7 5 pengulangan", bold=base_bold, size_pt=size_pt)
    elif e.startswith("S_{\\text{") and e.endswith("}}"):
        sub_txt = e[len("S_{\\text{"):-2]
        add_run_styled(p, "S", bold=base_bold, italic=True, size_pt=size_pt)
        add_run_styled(p, sub_txt, bold=base_bold, italic=False, size_pt=size_pt, sub=True)
    else:
        raise ValueError(f"Inline LaTeX tidak dikenali: {e}")


# Tokenisasi inline Markdown: code, math, bold+italic, bold, italic
INLINE_TOKEN_RE = re.compile(
    r"(`[^`]+`)"                          # 1: inline code
    r"|(\$(?!\$)[^$]+\$)"                 # 2: inline math
    r"|(\*\*\*[^*]+?\*\*\*)"              # 3: bold+italic
    r"|(\*\*[^*]+?\*\*)"                  # 4: bold (may contain inline code/math/italic? handled recursively)
    r"|(\*[^*]+?\*)"                      # 5: italic
)

# Lebih akurat untuk nested bold yang berisi italic/code/math (contoh: **... ($N$) ...** atau **`0`**)
OUTER_TOKEN_RE = re.compile(
    r"(`[^`]+`)"                          # 1: inline code
    r"|(\$(?!\$)[^$]+\$)"                 # 2: inline math
    r"|(\*\*\*(.+?)\*\*\*)"               # 3,4: bold+italic
    r"|(\*\*(.+?)\*\*)"                   # 5,6: bold (inner parsed recursively)
    r"|(\*([^*]+?)\*)"                    # 7,8: italic
)


def append_inline_markdown(p, text, base_bold=False, base_italic=False, size_pt=None, code_size_pt=None):
    pos = 0
    for m in OUTER_TOKEN_RE.finditer(text):
        if m.start() > pos:
            add_run_styled(p, text[pos:m.start()], bold=base_bold, italic=base_italic, size_pt=size_pt)
        if m.group(1) is not None:
            code_txt = m.group(1)[1:-1]
            add_run_styled(
                p,
                code_txt,
                bold=base_bold,
                italic=base_italic,
                code=True,
                size_pt=code_size_pt if code_size_pt is not None else 10.5,
            )
        elif m.group(2) is not None:
            render_inline_math(p, m.group(2)[1:-1], base_bold=base_bold, size_pt=size_pt)
        elif m.group(3) is not None:
            append_inline_markdown(
                p, m.group(4), base_bold=True, base_italic=True, size_pt=size_pt, code_size_pt=code_size_pt
            )
        elif m.group(5) is not None:
            append_inline_markdown(
                p, m.group(6), base_bold=True, base_italic=base_italic, size_pt=size_pt, code_size_pt=code_size_pt
            )
        elif m.group(7) is not None:
            append_inline_markdown(
                p, m.group(8), base_bold=base_bold, base_italic=True, size_pt=size_pt, code_size_pt=code_size_pt
            )
        pos = m.end()
    if pos < len(text):
        add_run_styled(p, text[pos:], bold=base_bold, italic=base_italic, size_pt=size_pt)


# ---------------------------------------------------------------------------
# Helper Tabel & Kotak SQL
# ---------------------------------------------------------------------------
def set_table_fixed_width(table, col_widths_dxa, cell_mar=(80, 120, 80, 120), style_name="TableGrid"):
    tbl = table._tbl
    tblPr = tbl.tblPr
    if style_name:
        tblStyle = tblPr.find(qn("w:tblStyle"))
        if tblStyle is None:
            tblStyle = OxmlElement("w:tblStyle")
            tblPr.insert(0, tblStyle)
        tblStyle.set(qn("w:val"), style_name)

    for tag in ("w:tblW", "w:jc", "w:tblLayout", "w:tblCellMar"):
        old = tblPr.find(qn(tag))
        if old is not None:
            tblPr.remove(old)

    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(sum(col_widths_dxa)))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    jc = OxmlElement("w:jc")
    jc.set(qn("w:val"), "center")
    tblPr.append(jc)

    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)

    if cell_mar is not None:
        t, r, b, l = cell_mar
        mar = parse_xml(
            f'<w:tblCellMar {nsdecls("w")}>'
            f'<w:top w:w="{t}" w:type="dxa"/>'
            f'<w:left w:w="{l}" w:type="dxa"/>'
            f'<w:bottom w:w="{b}" w:type="dxa"/>'
            f'<w:right w:w="{r}" w:type="dxa"/>'
            f'</w:tblCellMar>'
        )
        tblPr.append(mar)

    tblGrid = tbl.tblGrid
    if tblGrid is not None:
        tbl.remove(tblGrid)
    new_grid = OxmlElement("w:tblGrid")
    for w in col_widths_dxa:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        new_grid.append(gc)
    tbl.insert(1, new_grid)


def set_cell_width_and_style(cell, width_dxa, shade=None, borders=None, valign="center"):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("w:tcW", "w:shd", "w:tcBorders", "w:vAlign"):
        old = tcPr.find(qn(tag))
        if old is not None:
            tcPr.remove(old)
    tcW = OxmlElement("w:tcW")
    tcW.set(qn("w:w"), str(width_dxa))
    tcW.set(qn("w:type"), "dxa")
    tcPr.append(tcW)
    if borders is not None:
        tcPr.append(parse_xml(borders))
    if shade is not None:
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{shade}"/>'))
    if valign:
        va = OxmlElement("w:vAlign")
        va.set(qn("w:val"), valign)
        tcPr.append(va)


def add_sql_box(doc, sql_lines):
    tbl = doc.add_table(rows=1, cols=1)
    set_table_fixed_width(tbl, [BODY_WIDTH_DXA], cell_mar=(100, 140, 100, 140), style_name=None)
    row = tbl.rows[0]
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    jc = OxmlElement("w:jc")
    jc.set(qn("w:val"), "center")
    trPr.append(jc)

    borders = (
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        f'</w:tcBorders>'
    )
    cell = row.cells[0]
    set_cell_width_and_style(cell, BODY_WIDTH_DXA, shade="F7F7F7", borders=borders, valign="top")

    # Tulis setiap baris SQL sebagai paragraf tersendiri di dalam kotak agar rapat & bersih
    for idx, line in enumerate(sql_lines):
        p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        set_p_spacing(p, before_dxa=0, after_dxa=0, line_dxa=220)
        add_run_styled(p, line, code=True, size_pt=8.5)

    # Beri sedikit jarak bawah setelah kotak SQL
    sp_after = doc.add_paragraph()
    set_p_spacing(sp_after, before_dxa=0, after_dxa=120, line_dxa=120)


def add_markdown_table(doc, md_rows):
    """Render Tabel Markdown (Tabel 3.1: 4 kolom; Tabel 3.2: 8 kolom dengan vMerge)."""
    parsed = []
    for row_str in md_rows:
        cells = [c.strip() for c in row_str.strip().strip("|").split("|")]
        parsed.append(cells)
    # Buang baris pemisah | :--- | ... |
    header = parsed[0]
    data_rows = parsed[2:]
    ncols = len(header)

    if ncols == 4:
        col_widths = [1588, 1361, 3005, 1984]  # Sum = 7938 dxa (persis Tabel 3.1 asli)
        font_pt = 9.5
        code_pt = 9.0
        cell_mar = (80, 120, 80, 120)
        use_vmerge = False
    elif ncols == 8:
        # Tabel 3.2 (8 kolom, Sum = 7938 dxa = 14,0 cm)
        col_widths = [980, 1450, 1050, 890, 1050, 830, 830, 858]
        font_pt = 9.0
        code_pt = 8.5
        cell_mar = (60, 60, 60, 60)
        use_vmerge = True
    else:
        base = BODY_WIDTH_DXA // ncols
        col_widths = [base] * ncols
        col_widths[-1] += BODY_WIDTH_DXA - sum(col_widths)
        font_pt = 9.0
        code_pt = 8.5
        cell_mar = (60, 80, 60, 80)
        use_vmerge = False

    assert sum(col_widths) == BODY_WIDTH_DXA

    tbl = doc.add_table(rows=1 + len(data_rows), cols=ncols)
    set_table_fixed_width(tbl, col_widths, cell_mar=cell_mar, style_name="TableGrid")

    # Header row
    hdr_row = tbl.rows[0]
    hdr_trPr = hdr_row._tr.get_or_add_trPr()
    hdr_trPr.append(OxmlElement("w:tblHeader"))
    hdr_trPr.append(OxmlElement("w:cantSplit"))
    for c_idx, htext in enumerate(header):
        cell = hdr_row.cells[c_idx]
        set_cell_width_and_style(cell, col_widths[c_idx], shade="EAEAEA", valign="center")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_p_spacing(p, before_dxa=60, after_dxa=60, line_dxa=240)
        append_inline_markdown(p, htext, base_bold=True, size_pt=font_pt, code_size_pt=code_pt)

    # Data rows
    for r_idx, rcells in enumerate(data_rows):
        row = tbl.rows[r_idx + 1]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        for c_idx, ctext in enumerate(rcells):
            cell = row.cells[c_idx]
            set_cell_width_and_style(cell, col_widths[c_idx], valign="center")
            if use_vmerge and c_idx == 0:
                tcPr = cell._tc.get_or_add_tcPr()
                vm = OxmlElement("w:vMerge")
                if ctext != "":
                    vm.set(qn("w:val"), "restart")
                tcPr.append(vm)
            p = cell.paragraphs[0]
            if ncols == 8 and c_idx in (0, 2, 3, 4, 5, 6, 7):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            set_p_spacing(p, before_dxa=50, after_dxa=50, line_dxa=240)
            if ctext:
                append_inline_markdown(p, ctext, size_pt=font_pt, code_size_pt=code_pt)

    sp_after = doc.add_paragraph()
    set_p_spacing(sp_after, before_dxa=0, after_dxa=120, line_dxa=120)


def add_figure(doc, caption_text, image_path):
    """Sisipkan gambar dari image/ + keterangan Gambar bernomor (sesuai template kampus)."""
    cfg = IMAGE_CONFIG.get(image_path, {"width_cm": 13.0})
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.keep_with_next = True
    set_p_spacing(p_img, before_dxa=160, after_dxa=80, line_dxa=240)
    run = p_img.add_run()
    run.add_picture(image_path, width=Cm(cfg["width_cm"]))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_p_spacing(p_cap, before_dxa=0, after_dxa=240, line_dxa=276)
    m = re.match(r"^(Gambar\s+\d+\.\d+)\s+(.*)$", caption_text.strip())
    if m:
        add_run_styled(p_cap, m.group(1) + " ", bold=True, size_pt=11)
        append_inline_markdown(p_cap, m.group(2), size_pt=11)
    else:
        add_run_styled(p_cap, caption_text.strip(), bold=True, size_pt=11)


# ---------------------------------------------------------------------------
# Parser Markdown -> DOCX
# ---------------------------------------------------------------------------
def append_markdown_file(doc, md_path, is_bibliography=False, add_page_break_before=False):
    if add_page_break_before:
        doc.add_page_break()

    with open(md_path, "r", encoding="utf-8") as f:
        lines = [ln.rstrip("\r\n") for ln in f.readlines()]

    i = 0
    n = len(lines)
    while i < n:
        raw = lines[i]
        stripped = raw.strip()

        # 1. Abaikan baris kosong dan garis pemisah horizontal ---
        if not stripped or stripped == "---":
            i += 1
            continue

        # 2. Abaikan blok catatan tipografi (> ...) pada Daftar Pustaka
        if is_bibliography and stripped.startswith(">"):
            i += 1
            continue

        # 3. Heading 1 (# BAB I, # PENDAHULUAN, # DAFTAR PUSTAKA)
        if stripped.startswith("# ") and not stripped.startswith("## "):
            title = stripped[2:].strip()
            # Cek apakah baris berikutnya juga Heading 1 (mis. # BAB I diikuti # PENDAHULUAN)
            next_is_h1 = (i + 1 < n and lines[i + 1].strip().startswith("# ") and not lines[i + 1].strip().startswith("## "))
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            set_p_spacing(p, before_dxa=0, after_dxa=0 if next_is_h1 else 360, line_dxa=276)
            add_run_styled(p, title, bold=True, size_pt=14)
            i += 1
            continue

        # 4. Heading 2 (## 1.1 ...)
        if stripped.startswith("## ") and not stripped.startswith("### "):
            title = stripped[3:].strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.keep_with_next = True
            set_p_spacing(p, before_dxa=240, after_dxa=120, line_dxa=360)
            append_inline_markdown(p, title, base_bold=True, size_pt=12)
            i += 1
            continue

        # 5. Heading 3 (### 3.1.1 ...)
        if stripped.startswith("### "):
            title = stripped[4:].strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.keep_with_next = True
            set_p_spacing(p, before_dxa=200, after_dxa=80, line_dxa=360)
            append_inline_markdown(p, title, base_bold=True, size_pt=12)
            i += 1
            continue

        # 6. Blok Kode SQL (```sql) atau Blok Penanda Gambar (``` diikuti [Gambar ...])
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            block_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                block_lines.append(lines[i])
                i += 1
            i += 1  # lewati ``` penutup

            # Deteksi penanda gambar
            joined = "\n".join(block_lines)
            img_match = re.search(r"image/\d+\.\d+\.jpg", joined)
            cap_match = re.search(r"\[(Gambar\s+[^\]]+)\]", joined)
            if lang == "" and img_match and cap_match:
                add_figure(doc, cap_match.group(1), img_match.group(0))
            else:
                add_sql_box(doc, block_lines)
            continue

        # 7. Blok Persamaan Display LaTeX ($$...$$)
        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            expr = stripped[2:-2].strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_p_spacing(p, before_dxa=80, after_dxa=80, line_dxa=240)
            # Jika berada di dalam list berindentasi, beri left indent 709 dxa agar sejajar blok list
            if raw.startswith("   "):
                set_p_indent(p, left_dxa=709)
            p._p.append(build_omml_display(expr))
            i += 1
            continue

        # 8. Tabel Markdown (| ... |)
        if stripped.startswith("|"):
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i])
                i += 1
            add_markdown_table(doc, tbl_lines)
            continue

        # 9. Judul Tabel (**Tabel 3.1 ...** atau **Tabel 3.2 ...**)
        m_tbl_cap = re.match(r"^\*\*(Tabel\s+\d+\.\d+.*)\*\*$", stripped)
        if m_tbl_cap:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.keep_with_next = True
            set_p_spacing(p, before_dxa=240, after_dxa=80, line_dxa=276)
            append_inline_markdown(p, m_tbl_cap.group(1), base_bold=True, size_pt=11, code_size_pt=10.0)
            i += 1
            continue

        # 10. Entri Daftar Pustaka (Hanging Indent 1,27 cm = 720 dxa)
        if is_bibliography:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            set_p_spacing(p, before_dxa=0, after_dxa=120, line_dxa=276)
            set_p_indent(p, left_dxa=720, hanging_dxa=720)
            append_inline_markdown(p, stripped, size_pt=12)
            i += 1
            continue

        # 11. Nested bullet item (contoh: "   * ..." atau "  * ...")
        m_sub_bullet = re.match(r"^\s{2,}\*\s+(.*)$", raw)
        if m_sub_bullet:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            set_p_spacing(p, before_dxa=40, after_dxa=40, line_dxa=360)
            set_p_indent(p, left_dxa=1077, hanging_dxa=240)
            add_run_styled(p, "\u25e6 ")
            append_inline_markdown(p, m_sub_bullet.group(1).strip())
            i += 1
            continue

        # 12. Top-level numbered list item (1. ...)
        m_num = re.match(r"^(\d+\.)\s+(.*)$", raw)
        if m_num:
            num_lbl, content = m_num.group(1), m_num.group(2).strip()
            has_cont = (
                i + 1 < n
                and lines[i + 1].startswith("   ")
                and not lines[i + 1].strip().startswith("*")
                and not lines[i + 1].strip().startswith("$$")
                and lines[i + 1].strip() != ""
            )
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            set_p_spacing(p, before_dxa=40, after_dxa=0 if has_cont else 40, line_dxa=360)
            set_p_indent(p, left_dxa=709, hanging_dxa=340)
            if has_cont:
                p.paragraph_format.keep_with_next = True
            add_run_styled(p, num_lbl + " ")
            append_inline_markdown(p, content)
            i += 1
            continue

        # 13. Top-level bullet list item (* ...)
        m_bul = re.match(r"^\*\s+(.*)$", raw)
        if m_bul:
            content = m_bul.group(1).strip()
            has_cont = (
                i + 1 < n
                and lines[i + 1].startswith("  ")
                and not lines[i + 1].strip().startswith("*")
                and lines[i + 1].strip() != ""
            )
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            set_p_spacing(p, before_dxa=40, after_dxa=0 if has_cont else 40, line_dxa=360)
            set_p_indent(p, left_dxa=709, hanging_dxa=340)
            if has_cont:
                p.paragraph_format.keep_with_next = True
            add_run_styled(p, "\u2022 ")
            append_inline_markdown(p, content)
            i += 1
            continue

        # 14. Sub-judul skenario tebal berdiri sendiri (**1. Skenario A ...** diikuti deskripsi)
        if stripped.startswith("**") and stripped.endswith("**") and raw.endswith("  "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.keep_with_next = True
            set_p_spacing(p, before_dxa=140, after_dxa=40, line_dxa=360)
            append_inline_markdown(p, stripped)
            i += 1
            continue

        # 15. Paragraf lanjutan berindentasi di bawah item daftar (mis. "   Penelitian ini..." atau "  Bab pertama...")
        if raw.startswith("  ") and not stripped.startswith("*"):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            set_p_spacing(p, before_dxa=0, after_dxa=80, line_dxa=360)
            set_p_indent(p, left_dxa=709)
            append_inline_markdown(p, stripped)
            i += 1
            continue

        # 16. Paragraf prosa standar (indentasi baris pertama 1,25 cm = 709 dxa)
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        set_p_spacing(p, before_dxa=0, after_dxa=0, line_dxa=360)
        set_p_indent(p, first_line_dxa=709)
        append_inline_markdown(p, stripped)
        i += 1


def export_all():
    os.makedirs(OUT_DIR, exist_ok=True)
    chapters = [
        ("hasil_revisi/02_Bab1_Pendahuluan_Revisi.md", "02_Bab1_Pendahuluan.docx", False),
        ("hasil_revisi/03_Bab2_Landasan_Teori_Revisi.md", "03_Bab2_Landasan_Teori.docx", False),
        ("hasil_revisi/04_Bab3_Metodologi_Penelitian_Revisi.md", "04_Bab3_Metodologi_Penelitian.docx", False),
        ("hasil_revisi/05_Daftar_Pustaka_Revisi.md", "05_Daftar_Pustaka.docx", True),
    ]

    # 1. Ekspor per berkas
    for src_md, out_name, is_bib in chapters:
        doc = init_document()
        append_markdown_file(doc, src_md, is_bibliography=is_bib, add_page_break_before=False)
        out_path = os.path.join(OUT_DIR, out_name)
        doc.save(out_path)
        print(f"Saved: {out_path} ({os.path.getsize(out_path):,} bytes)")

    # 2. Ekspor gabungan utuh
    combined = init_document()
    for idx, (src_md, _, is_bib) in enumerate(chapters):
        append_markdown_file(combined, src_md, is_bibliography=is_bib, add_page_break_before=(idx > 0))
    combined_path = os.path.join(OUT_DIR, "Naskah_PI_Bab1_sd_DaftarPustaka_Naufal_Ali_Hilmi_Revisi.docx")
    combined.save(combined_path)
    print(f"Saved: {combined_path} ({os.path.getsize(combined_path):,} bytes)")


if __name__ == "__main__":
    export_all()
