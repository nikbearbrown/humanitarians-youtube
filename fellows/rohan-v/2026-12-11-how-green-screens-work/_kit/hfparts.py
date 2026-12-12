"""Small HUD building blocks shared by the week-14/15 build_hf.py files (on top of hfkit.Frame).

All sizes are multiples of the frame's label size, so the GATE T type floor (>= 0.9x label) holds in both aspects.
"""
import numpy as np


def caps(t, size, color, extra=""):
    return f'<div class="caps" style="font-size:{size}px; color:{color}; {extra}">{t}</div>'


def panel(f, pid, y, inner, w=None, x=None, pad=(0.7, 0.9)):
    s = f.s_label
    f.add(f'<div id="{pid}" class="glass" style="left:{f.hx if x is None else x}px; top:{y}px; width:{f.hw if w is None else w}px; '
          f'padding:{s * pad[0]}px {s * pad[1]}px;">{inner}</div>')


def chip_row(f, items, soft):
    """A row of small colour keys: [(label, color)]."""
    s = f.s_label
    return ('<div style="display:flex; flex-wrap:wrap; gap:' + f'{s * 0.5}px {s * 1.1}px; margin-top:{s * 0.5}px;">' +
            "".join(f'<span style="display:flex; align-items:center; gap:{s * 0.4}px;"><span style="width:{s * 0.9}px; height:{s * 0.22}px; '
                    f'border-radius:{s * 0.11}px; background:{c}; box-shadow:0 0 {s * 0.25}px {c};"></span>'
                    f'<span class="caps" style="font-size:{s * 0.9}px; color:{soft};">{t}</span></span>' for t, c in items) + "</div>")


def card(f, cid, y, big, col, line1, line2, text, soft, big_size=2.0):
    """A glass card: a big number/word on the left, two caps lines on the right."""
    s = f.s_label
    f.add(f'<div id="{cid}" class="glass" style="left:{f.hx}px; top:{y}px; width:{f.hw}px; display:flex; gap:{s * 1.0}px; align-items:center; padding:{s * 0.7}px {s * 0.9}px;">'
          f'<div class="num" style="flex:none; font-size:{s * big_size}px; color:{col};">{big}</div>'
          f'<div>{caps(line1, s, text, "white-space:normal; line-height:1.3;")}{caps(line2, s * 0.9, soft, f"margin-top:{s * 0.3}px; white-space:normal; line-height:1.35;")}</div></div>')


def hbars(f, rows, w, soft, vmax=None, fmt="{:,}", idp="hb", numsize=1.25, gap=0.55):
    """Labelled horizontal bars inside a panel: rows = [(label, value, color)]. Returns HTML; bars grow from #{idp}{i}-f."""
    s = f.s_label
    vmax = vmax or max(v for _, v, _ in rows)
    out = []
    for i, (lab, v, col) in enumerate(rows):
        out.append(f'<div id="{idp}{i}" style="margin-top:{s * gap}px;"><div style="display:flex; justify-content:space-between; align-items:baseline;">'
                   f'<span class="caps" style="font-size:{s * 0.9}px; color:{soft};">{lab}</span>'
                   f'<span class="num" style="font-size:{s * numsize}px; color:{col};">{fmt.format(v)}</span></div>'
                   f'<div style="margin-top:{s * 0.25}px; height:{s * 0.32}px; border-radius:{s * 0.16}px; background:rgba(255,255,255,0.08);">'
                   f'<div id="{idp}{i}-f" style="width:{max(v / vmax, 0.004) * 100:.1f}%; height:100%; border-radius:{s * 0.16}px; background:{col}; '
                   f'box-shadow:0 0 {s * 0.2}px {col};"></div></div></div>')
    return "".join(out)


def chart_path(xs, ys, w, h, ylo, yhi, xlo=None, xhi=None, logx=False):
    xs = np.asarray(xs, float)
    if logx:
        xs = np.log10(xs)
    x0 = xs[0] if xlo is None else (np.log10(xlo) if logx else xlo)
    x1 = xs[-1] if xhi is None else (np.log10(xhi) if logx else xhi)
    pts = []
    for x, y in zip(xs, ys):
        px = (x - x0) / (x1 - x0) * w
        py = h - (min(max(y, ylo), yhi) - ylo) / (yhi - ylo) * h
        pts.append(f"{px:.1f},{py:.1f}")
    return "M" + " L".join(pts)
