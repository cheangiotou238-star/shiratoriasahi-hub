# -*- coding: utf-8 -*-
"""Generate chart-post02-global-vs-japan.png (16:9, 2880x1620). Headless-safe.

Clean left/right double-panel card layout drawn on an explicit 0-16 x 0-9
canvas so every coordinate maps directly to the requested spec.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# ---- palette ------------------------------------------------------------
BG        = "#0B0F19"   # deep sea black (canvas)
PANEL     = "#111827"   # dark gray panel
CARD      = "#0B0F19"   # deep black rounded card
CARD_EDGE = "#1E293B"   # faint card border
INK       = "#F1F5F9"   # white
INK_SOFT  = "#94A3B8"   # gray
CORAL     = "#FF4D6D"
CYAN      = "#00F5D4"

FIG_W = 16.0
FIG_H = 9.0
DPI   = 180
PPU   = DPI   # 1 data unit == 1 inch == 180 px (axes fills the full 16x9 figure)

# ---- data ---------------------------------------------------------------
GLOBAL = [
    ("#1", "Otonoke",              "(Creepy Nuts · Dandadan OP)",         "Japan Hot 100: #16"),
    ("#2", "Bling-Bang-Bang-Born", "(Creepy Nuts · Mashle OP)",           "Japan Hot 100: #19"),
    ("#3", "TOKYO DRIFT",          "(TERIYAKI BOYZ · Catalog Evergreen)", "Japan Hot 100: Unranked"),
    ("#4", "IRIS OUT",             "(Kenshi Yonezu · Chainsaw Man)",      "Japan Hot 100: #4"),
]
JAPAN = [
    ("#1", "Lilac",   "(Mrs. GREEN APPLE · Oblivion Battery OP)", "Domestic #1 Engine"),
    ("#2", "Darling", "(Mrs. GREEN APPLE · NHK 18 Fes Theme)",    "5 of Top 10 Domestic"),
    ("#3", "APT.",    "(ROSÉ & Bruno Mars · Global Collab)",      "Western Crossover"),
    ("#4", "IRIS OUT", "(Kenshi Yonezu · Chainsaw Man)",          "Global Excl. JP: #4"),
]

# ---- figure (full-figure axes == 0-16 x 0-9 canvas) ---------------------
fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=DPI)
fig.patch.set_facecolor(BG)
ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.set_facecolor(BG)
ax.axis("off")

fig.canvas.draw()
renderer = fig.canvas.get_renderer()


def measure(text, fontsize, weight="normal"):
    """Return (width, height) of *text* in data units."""
    t = ax.text(0, 0, text, fontsize=fontsize, weight=weight, color=INK,
                va="center", ha="left")
    bb = t.get_window_extent(renderer=renderer)
    w = bb.width / PPU
    h = bb.height / PPU
    t.remove()
    return w, h


def round_rect(x, y, w, h, facecolor, edgecolor, lw=1.0, rounding=0.14, zorder=2):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size={:.4f}".format(rounding),
        facecolor=facecolor, edgecolor=edgecolor, linewidth=lw, zorder=zorder))


def rich_text(x, y, parts, va="center"):
    """Draw left-aligned, multi-style inline text.

    parts = [(text, kwargs)]; kwargs may carry 'gap' = data-unit advance
    added after that segment. Returns the final x after the last segment.
    """
    cx = x
    for text, kw in parts:
        fs = kw.get("fontsize", 13)
        wt = kw.get("weight", "normal")
        col = kw.get("color", INK)
        gap = kw.get("gap", 0.12)
        clean = {k: v for k, v in kw.items()
                 if k not in ("gap", "color", "fontsize", "weight")}
        ax.text(cx, y, text, fontsize=fs, weight=wt, color=col,
                va=va, ha="left", **clean)
        w, _ = measure(text, fs, wt)
        cx += w + gap
    return cx


def filled_capsule(x, y_center, text, accent, fontsize,
                   pad_x=0.28, pad_y=0.12, zorder=5):
    w_text, h_text = measure(text, fontsize, "bold")
    w = w_text + 2 * pad_x
    h = h_text + 2 * pad_y
    y0 = y_center - h / 2
    round_rect(x, y0, w, h, accent, accent, lw=0, rounding=h / 2, zorder=zorder)
    ax.text(x + w / 2, y_center, text, fontsize=fontsize, weight="bold",
            color=BG, va="center", ha="center", zorder=zorder + 1)
    return x + w


def outline_capsule(right_x, y_center, text, accent, fontsize,
                    pad_x=0.09, pad_y=0.05, zorder=5):
    w_text, h_text = measure(text, fontsize, "bold")
    w = w_text + 2 * pad_x
    h = h_text + 2 * pad_y
    x0 = right_x - w
    y0 = y_center - h / 2
    round_rect(x0, y0, w, h, BG, accent, lw=1.1, rounding=h / 2, zorder=zorder)
    ax.text(x0 + w / 2, y_center, text, fontsize=fontsize, weight="bold",
            color=accent, va="center", ha="center", zorder=zorder + 1)
    return x0


# ---- top area (x=0.75 left-aligned, y=7.3~8.5) --------------------------
ax.text(0.75, 8.48,
        "ANIMETRICS | CROSS-MARKET STREAMING INTELLIGENCE · REPORT #02",
        va="top", ha="left", fontsize=13, weight="bold", color=CYAN)
ax.text(0.75, 8.02,
        "Japan Domestic #1 vs. Global #1: The 2025 Chart Divergence",
        va="top", ha="left", fontsize=28, weight="bold", color=INK)
ax.text(0.75, 7.48,
        "Billboard JAPAN 2025 Year-End Rankings: Global Excl. Japan vs. Domestic Japan Hot 100",
        va="top", ha="left", fontsize=15, color=INK_SOFT)

# ---- central left/right panels (y=2.05~6.95, height 4.9) ----------------
LX, LY, LW, LH = 0.75, 2.05, 6.95, 4.90
RX, RY, RW, RH = 8.30, 2.05, 6.95, 4.90

round_rect(LX, LY, LW, LH, PANEL, CORAL, lw=1.6, rounding=0.22, zorder=2)
round_rect(RX, RY, RW, RH, PANEL, CYAN,  lw=1.6, rounding=0.22, zorder=2)

filled_capsule(LX + 0.24, LY + LH - 0.40, "GLOBAL JAPAN SONGS EXCL. JAPAN",
               CORAL, 12.5, pad_x=0.28, pad_y=0.12)
filled_capsule(RX + 0.24, RY + RH - 0.40, "DOMESTIC JAPAN HOT 100",
               CYAN, 12.5, pad_x=0.28, pad_y=0.12)

CARD_H   = 0.76
PITCH    = 0.94
CARD_TOP = 5.92   # top edge of the first (rank #1) card


def draw_cards(panel_x, panel_w, accent, data):
    card_x = panel_x + 0.08
    card_w = panel_w - 0.16
    for i, (rank, name, ctx, tag) in enumerate(data):
        top = CARD_TOP - i * PITCH
        round_rect(card_x, top - CARD_H, card_w, CARD_H,
                   CARD, CARD_EDGE, lw=1.0, rounding=0.14, zorder=3)
        cy = top - CARD_H / 2
        # all card text is left-aligned -> no clipping of song names
        rich_text(card_x + 0.10, cy, [
            (rank, dict(color=accent,   weight="bold", fontsize=13, gap=0.07)),
            (name, dict(color=INK,      weight="bold", fontsize=13, gap=0.09)),
            (ctx,  dict(color=INK_SOFT, fontsize=10)),
        ])
        outline_capsule(card_x + card_w - 0.08, cy, tag, accent, fontsize=9)


draw_cards(LX, LW, CORAL, GLOBAL)
draw_cards(RX, RW, CYAN,  JAPAN)

# ---- bottom full-width conclusion banner (x=0.75~15.25, y=0.88~1.75) ----
BX, BY, BW, BH = 0.75, 0.88, 14.50, 0.87
round_rect(BX, BY, BW, BH, PANEL, PANEL, lw=0, rounding=0.16, zorder=2)
ax.text(BX + 0.26, BY + BH - 0.12,
        "KEY STRUCTURAL TAKEAWAY (2023–2025 GLOBAL EXCL. JAPAN #1 STREAK)",
        va="top", ha="left", fontsize=12, weight="bold", color=CORAL)
ax.text(BX + 0.26, BY + BH - 0.49,
        "3 Consecutive Global #1s — Idol (2023) → Bling-Bang-Bang-Born (2024) → Otonoke (2025) — are all high-hook Anime OPs.",
        va="top", ha="left", fontsize=14, color=INK)

# ---- footer (y=0.42) ----------------------------------------------------
ax.text(0.75, 0.42, "Source: Billboard JAPAN 2025 Year-End Charts",
        va="center", ha="left", fontsize=12, color=INK_SOFT)
ax.text(15.25, 0.42, "Animetrics | @JPopMetrics",
        va="center", ha="right", fontsize=12, weight="bold", color=CYAN)

# ---- save ---------------------------------------------------------------
out = "chart-post02-global-vs-japan.png"
fig.savefig(out, dpi=DPI, facecolor=BG)
plt.close(fig)
print("saved", out)
