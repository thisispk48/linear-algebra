"""
Shared utilities for linear algebra visualizations built on top of Manim.
"""
import numpy as np
from manim import *

# Constant color definitions for linear algebra visualizations
VEC_A_COLOR = BLUE
VEC_B_COLOR = RED
VEC_C_COLOR = TEAL
RESULT_COLOR = YELLOW
SPAN_COLOR = YELLOW_A
GRID_COLOR = GRAY_D
BASIS_I_COLOR = GREEN
BASIS_J_COLOR = GOLD


def create_plane(x_range=(-7, 7, 1), y_range=(-4, 4, 1)):
    """
    Return a NumberPlane using the project's standard 3Blue1Brown-style grid
    so every concept shares a consistent backdrop.
    """
    return NumberPlane(
        x_range=list(x_range),
        y_range=list(y_range),
        background_line_style={
            "stroke_color": GRID_COLOR,
            "stroke_width": 2,
            "stroke_opacity": 0.6,
        },
    )


def create_labeled_vector(
    vector_coord, 
    label_text, 
    color=VEC_A_COLOR, 
    stroke_width=6, 
    buff=0.25,
    use_tex=True
):
    """
    Creates a styled Vector arrow with an attached label.

    When use_tex is True the label is rendered with MathTex (requires a LaTeX
    install). Set use_tex to False to fall back to a plain Text label, which
    renders without LaTeX.
    """
    vector = Vector(vector_coord, color=color, stroke_width=stroke_width)
    label = MathTex(label_text, color=color) if use_tex else Text(label_text, color=color)
    label.next_to(vector.get_end(), direction=vector.get_end(), buff=buff)
    return VGroup(vector, label)


# ---------------------------------------------------------------------------
# Reusable animation templates
#
# These exist so that recurring ideas (scaling a vector by a live scalar,
# building a combination of two vectors, showing a live coefficient readout)
# look and behave IDENTICALLY across concepts. Reuse these rather than
# hand-rolling a new variant per file.
# ---------------------------------------------------------------------------

def moving_scaled_vector(base, tracker, color):
    """A vector that is `tracker` times `base`, redrawn live as the tracker moves.

    Falls back to a Dot at (near) zero length so Manim never builds a degenerate
    arrow. Scaling never changes the colour — it is still the same vector.
    """
    base = np.array(base, dtype=float)

    def build():
        p = tracker.get_value() * base
        if np.linalg.norm(p) < 1e-3:
            return Dot(ORIGIN, color=color)
        return Vector(p, color=color)

    return always_redraw(build)


def combination_parts(u, v, a, b,
                      u_color=VEC_A_COLOR, v_color=VEC_B_COLOR, point_color=RESULT_COLOR):
    """Live pieces of a two-vector combination  a*u + b*v.

    Returns (au, bv, point):
      - au:    a*u drawn from the origin (u_color)
      - bv:    b*v laid tip-to-tail on au (v_color)
      - point: the resulting tip a*u + b*v (point_color)
    Everything redraws itself as the trackers a and b change; zero-length pieces
    fall back to a Dot.
    """
    u = np.array(u, dtype=float)
    v = np.array(v, dtype=float)

    def make_au():
        p = a.get_value() * u
        if np.linalg.norm(p) < 1e-3:
            return Dot(ORIGIN, color=u_color)
        return Vector(p, color=u_color)

    def make_bv():
        start = a.get_value() * u
        end = start + b.get_value() * v
        if np.linalg.norm(end - start) < 1e-3:
            return Dot(start, color=v_color)
        return Arrow(start, end, buff=0, color=v_color)

    au = always_redraw(make_au)
    bv = always_redraw(make_bv)
    point = always_redraw(
        lambda: Dot(a.get_value() * u + b.get_value() * v, color=point_color, radius=0.09)
    )
    return au, bv, point


def coeff_readout(expr_tex, expr_color, coeffs, corner=UR, scale=0.8):
    """A pinned live readout: a symbolic expression plus each coefficient's value.

    Args:
        expr_tex:   LaTeX for the symbolic combination, e.g. r"\\alpha\\vec{v}".
        expr_color: colour for that expression.
        coeffs:     list of (symbol_tex, tracker, colour); each renders as
                    "symbol = <live value>" in its own colour.
        corner:     which screen corner to pin to (default upper-right).

    Returns (group, numbers) so the caller can clear the number updaters later.
    """
    parts = [MathTex(expr_tex, color=expr_color).scale(scale)]
    numbers = []
    for symbol_tex, tracker, color in coeffs:
        parts.append(MathTex(",", color=expr_color).scale(scale))   # separator
        label = MathTex(symbol_tex + " =", color=color).scale(scale)
        number = DecimalNumber(
            tracker.get_value(), num_decimal_places=1, include_sign=True, color=color
        ).scale(scale)
        number.add_updater(lambda m, t=tracker: m.set_value(t.get_value()))
        parts.extend([label, number])
        numbers.append(number)
    # aligned_edge=DOWN keeps the expression, commas and coefficients on one
    # baseline (centre-alignment gets thrown off by the \vec arrow's extra height).
    row = VGroup(*parts).arrange(RIGHT, buff=0.16, aligned_edge=DOWN).to_corner(corner)
    if corner[1] > 0:                       # keep clear of a top-edge title
        row.shift(DOWN * 0.9)
    bg = BackgroundRectangle(row, color=BLACK, fill_opacity=0.7, buff=0.12)
    return VGroup(bg, row), numbers


def column_vector(name_tex, vec, color, scale=0.8):
    r"""A MathTex column-vector label, e.g.  \vec{v} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}.

    Pass name_tex="" to render just the bracketed column with no name.
    """
    vec = np.array(vec, dtype=float)
    body = r"\begin{bmatrix} %s \\ %s \end{bmatrix}" % (f"{vec[0]:g}", f"{vec[1]:g}")
    tex = (name_tex + " = " + body) if name_tex else body
    return MathTex(tex, color=color).scale(scale)


def labeled_vector(base, name_tex, color, direction=RIGHT, buff=0.25, scale=0.8):
    r"""Draw a vector together with its column-vector label next to the tip.

    Includes a BackgroundRectangle so background lines/shafts never cut through text.
    Automatically adjusts direction if vector lies horizontally along the axis.
    """
    base = np.array(base, dtype=float)
    vec = Vector(base, color=color)
    label = column_vector(name_tex, base, color, scale=scale)

    # Avoid horizontal alignment overlap when vector lies along x-axis
    if np.abs(base[1]) < 1e-3 and (direction is RIGHT or np.array_equal(direction, RIGHT)):
        direction = UR if base[0] >= 0 else UL

    label.next_to(vec.get_end(), direction, buff=buff)
    bg = BackgroundRectangle(label, color=BLACK, fill_opacity=0.85, buff=0.08)
    label_group = VGroup(bg, label)
    return vec, label_group


def smart_vec_label(tex, color, point, direction=UR, buff=0.15, scale=0.8):
    """Small MathTex label with BackgroundRectangle protection placed next to a point."""
    tex_mob = MathTex(tex, color=color).scale(scale).next_to(point, direction, buff=buff)
    bg = BackgroundRectangle(tex_mob, color=BLACK, fill_opacity=0.85, buff=0.08)
    return VGroup(bg, tex_mob)



def line_through(point, direction, color, length=14, stroke_width=3):
    """A full-width line through `point` along `direction` (drawn behind vectors)."""
    point = np.array(point, dtype=float)
    d = np.array(direction, dtype=float)
    d = d / np.linalg.norm(d)
    line = Line(point - length * d, point + length * d, color=color, stroke_width=stroke_width)
    line.set_z_index(-1)
    return line


def component_breakdown(vector_coord, color=VEC_A_COLOR, stroke_width=4):
    """
    Returns (x_arrow, y_arrow, x_line, y_line) showing horizontal and vertical
    component projections for a 2D vector coordinate [x, y, 0].
    """
    x, y = float(vector_coord[0]), float(vector_coord[1])
    tip = np.array([x, y, 0.0])
    x_proj = np.array([x, 0.0, 0.0])
    y_proj = np.array([0.0, y, 0.0])

    x_arrow = Arrow(ORIGIN, x_proj, buff=0, color=color, stroke_width=stroke_width)
    y_arrow = Arrow(x_proj, tip, buff=0, color=color, stroke_width=stroke_width)
    x_line = DashedLine(tip, x_proj, color=GRAY_B, stroke_width=2, dash_length=0.1)
    y_line = DashedLine(tip, y_proj, color=GRAY_B, stroke_width=2, dash_length=0.1)

    return VGroup(x_arrow, y_arrow, x_line, y_line)

