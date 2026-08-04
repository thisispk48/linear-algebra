"""
01 — Vectors: a single, continuous 3Blue1Brown-style tour of vector arithmetic.

This file contains ONE Scene (`Vectors`) that flows through every basic vector
operation in sequence, producing one combined video.

Render:
    ./render.sh src/concepts/01_vectors.py Vectors

Colour convention (kept consistent across every section):
    u  -> blue   (VEC_A_COLOR)
    v  -> red    (VEC_B_COLOR)
    w  -> teal   (VEC_C_COLOR)
    the final result of a section -> yellow (RESULT_COLOR)

Sections, in order:
    1. A vector
    2. Vector components (horizontal & vertical breakdown)
    3. The zero vector
    4. The negative of a vector
    5. A scalar multiple of a vector
    6. Vectors can move freely (equal vectors)
    7. Adding two vectors (slide each, then the parallelogram)
    8. Subtracting two vectors (tip-to-tail and tip-to-tip shortcut)
    9. Adding three vectors
"""
import numpy as np
from manim import *

from src.manim.utils import (
    VEC_A_COLOR,
    VEC_B_COLOR,
    VEC_C_COLOR,
    RESULT_COLOR,
    create_plane,
    moving_scaled_vector,
    coeff_readout,
    labeled_vector,
    component_breakdown,
)


def _vec_label(tex, color, point, direction=UR, buff=0.15):
    """Small MathTex label with BackgroundRectangle protection placed next to a point."""
    label = MathTex(tex, color=color).scale(0.8).next_to(point, direction, buff=buff)
    bg = BackgroundRectangle(label, color=BLACK, fill_opacity=0.85, buff=0.08)
    return VGroup(bg, label)


def _tip_to_tail(start, vec, color):
    """An arrow representing `vec` drawn starting from `start` (not the origin)."""
    return Arrow(start, np.array(start) + np.array(vec), buff=0, color=color)


class Vectors(Scene):
    """One continuous walkthrough of basic vector operations."""

    def construct(self):
        self.plane = create_plane()
        self.play(Create(self.plane), run_time=1.2)

        self._single_vector()
        self._components()
        self._zero_vector()
        self._negative_vector()
        self._scalar_multiple()
        self._equal_vectors()
        self._add_two()
        self._subtract_two()
        self._add_three()
        self._summary()
        self.wait(1)

    # --- helpers shared by the sections ------------------------------------

    def _title(self, text):
        """A readable section caption pinned to the top edge."""
        safe_text = text.replace("&", r"\&") if ("&" in text and r"\&" not in text) else text
        if any(tok in safe_text for tok in ["\\", "$", "_", "^", "{", "}"]):
            caption = MathTex(safe_text, font_size=36).to_edge(UP)
        else:
            caption = Text(text, font_size=32).to_edge(UP)
        caption.add_background_rectangle(color=BLACK, opacity=0.7, buff=0.12)
        return caption

    def _note(self, *tex_lines, scale=0.7):
        """A LaTeX note pinned to the bottom edge."""
        lines = VGroup(*[MathTex(line) for line in tex_lines]).arrange(DOWN, buff=0.18)
        lines.scale(scale).to_edge(DOWN)
        if lines.width > 12.5:
            lines.scale_to_fit_width(12.5)
        lines.add_background_rectangle(color=BLACK, opacity=0.7, buff=0.12)
        return lines

    def _reset(self, keep_plane=True):
        """Fade out non-grid mobjects before the next section."""
        leftovers = [m for m in self.mobjects if m is not self.plane]
        if leftovers:
            self.play(*[FadeOut(m) for m in leftovers])
        if not keep_plane and self.plane in self.mobjects:
            self.play(FadeOut(self.plane))

    # --- 1. a vector -------------------------------------------------------

    def _single_vector(self):
        title = self._title("A vector")
        self.play(FadeIn(title))

        coord = np.array([3, 2, 0])
        tail = Dot(ORIGIN, color=WHITE)
        v, label = labeled_vector(coord, r"\vec{v}", VEC_B_COLOR, direction=RIGHT)

        self.play(FadeIn(tail), GrowArrow(v))
        self.play(Write(label))
        note = self._note(r"\text{Tail at the origin} \cdot \text{length = magnitude} \cdot \text{tip points in its direction}")
        self.play(FadeIn(note))
        self.wait(1.8)
        self._reset()

    # --- 2. vector components ---------------------------------------------

    def _components(self):
        title = self._title("Vector Components")
        self.play(FadeIn(title))

        coord = np.array([3, 2, 0])
        v, label = labeled_vector(coord, r"\vec{v}", VEC_B_COLOR, direction=RIGHT)
        self.play(GrowArrow(v), Write(label))

        note1 = self._note(r"\text{A 2D vector splits into horizontal (x) and vertical (y) components}")
        self.play(FadeIn(note1))

        comp = component_breakdown(coord, color=VEC_B_COLOR)
        self.play(Create(comp), run_time=1.4)

        # Labels for x and y components
        x_label = MathTex(r"v_x = 3", color=VEC_B_COLOR).scale(0.75).next_to(coord[0] / 2 * RIGHT, DOWN)
        y_label = MathTex(r"v_y = 2", color=VEC_B_COLOR).scale(0.75).next_to(np.array([3, 1, 0]), RIGHT)

        self.play(Write(x_label), Write(y_label))
        self.wait(1.8)
        self._reset()

    # --- 3. the zero vector -----------------------------------------------

    def _zero_vector(self):
        title = self._title("The Zero Vector")
        self.play(FadeIn(title))

        zero_dot = Dot(ORIGIN, color=RESULT_COLOR, radius=0.1)
        zero_label = MathTex(r"\vec{0} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}", color=RESULT_COLOR).scale(0.85).next_to(zero_dot, UR)
        zero_label_bg = BackgroundRectangle(zero_label, color=BLACK, fill_opacity=0.7)

        self.play(FadeIn(zero_dot), Write(VGroup(zero_label_bg, zero_label)))

        note = self._note(
            r"\text{Magnitude } = 0 \text{, no direction} \cdot \text{The additive identity: } \vec{v} + \vec{0} = \vec{v}",
            r"\vec{v} + (-\vec{v}) = \vec{0}"
        )
        self.play(FadeIn(note))
        self.wait(2.0)
        self._reset()

    # --- 4. negative of a vector ------------------------------------------

    def _negative_vector(self):
        title = self._title("Negative of a vector")
        self.play(FadeIn(title))

        coord = np.array([3, 2, 0])
        v, v_label = labeled_vector(coord, r"\vec{v}", VEC_B_COLOR, direction=RIGHT)
        self.play(GrowArrow(v), Write(v_label))

        neg, neg_label = labeled_vector(-coord, r"-\vec{v}", RESULT_COLOR, direction=LEFT)
        self.play(TransformFromCopy(v, neg), Write(neg_label))
        note = self._note(r"\text{Same length, opposite direction}")
        self.play(FadeIn(note))
        self.wait(1.8)
        self._reset()

    # --- 5. scalar multiple -----------------------------------------------

    def _scalar_multiple(self):
        title = self._title("A scalar multiple of a vector")
        self.play(FadeIn(title))

        base = np.array([2, 1, 0])
        v_label = _vec_label(r"\vec{v}", VEC_B_COLOR, base)
        intro = Vector(base, color=VEC_B_COLOR)
        self.play(GrowArrow(intro), Write(v_label))
        self.wait(0.5)
        self.play(FadeOut(v_label))

        alpha = ValueTracker(1.0)
        vec = moving_scaled_vector(base, alpha, VEC_B_COLOR)
        readout, numbers = coeff_readout(
            r"\alpha\vec{v}", VEC_B_COLOR, [(r"\alpha", alpha, VEC_B_COLOR)]
        )
        self.remove(intro)
        self.add(vec, readout)

        for target in [2.0, 3.0, 0.5, -1.0, -2.0, 1.0]:
            self.play(alpha.animate.set_value(target), run_time=1.4)
            self.wait(0.4)

        vec.clear_updaters()
        for n in numbers:
            n.clear_updaters()
        self.wait(1.2)
        self._reset()

    # --- 6. vectors can move freely (equal vectors) -----------------------

    def _equal_vectors(self):
        title = self._title("Vectors can move freely")
        self.play(FadeIn(title))

        direction = np.array([2, 1, 0])
        arrow = Vector(direction, color=VEC_B_COLOR)
        self.play(GrowArrow(arrow))
        note = self._note(r"\text{Same magnitude and direction = the same vector, wherever it sits}")
        self.play(FadeIn(note))

        shifts = [np.array([-3, 1, 0]), np.array([1, -3, 0]), np.array([-4, -2, 0])]
        copies = [arrow.copy() for _ in shifts]
        self.play(*[c.animate.shift(s) for c, s in zip(copies, shifts)])
        self.wait(1.8)
        self._reset()

    # --- 7. adding two vectors --------------------------------------------

    def _add_two(self):
        title = self._title("Adding two vectors")
        self.play(FadeIn(title))

        u = np.array([3, 1, 0])
        v = np.array([1, 2, 0])
        vec_u = Vector(u, color=VEC_A_COLOR)
        vec_v = Vector(v, color=VEC_B_COLOR)
        u_label = _vec_label(r"\vec{u}", VEC_A_COLOR, vec_u.get_end(), DR)
        v_label = _vec_label(r"\vec{v}", VEC_B_COLOR, vec_v.get_end(), UL)
        self.play(GrowArrow(vec_u), GrowArrow(vec_v), Write(u_label), Write(v_label))
        self.wait(0.4)

        note1 = self._note(r"\text{Slide } \vec{v} \text{ to the tip of } \vec{u}\dots")
        self.play(FadeIn(note1))
        v_copy = vec_v.copy()
        self.play(v_copy.animate.shift(u))
        self.wait(0.5)
        self.play(v_copy.animate.shift(-u))
        self.play(FadeOut(v_copy), FadeOut(note1))

        note2 = self._note(r"\dots \text{or slide } \vec{u} \text{ to the tip of } \vec{v}")
        self.play(FadeIn(note2))
        u_copy = vec_u.copy()
        self.play(u_copy.animate.shift(v))
        self.wait(0.5)
        self.play(u_copy.animate.shift(-v))
        self.play(FadeOut(u_copy), FadeOut(note2))

        note3 = self._note(r"\text{Both meet at the same tip --- the parallelogram rule}")
        self.play(FadeIn(note3))
        v_at_u = Arrow(u, u + v, buff=0, color=VEC_B_COLOR).set_opacity(0.55)
        u_at_v = Arrow(v, v + u, buff=0, color=VEC_A_COLOR).set_opacity(0.55)
        self.play(GrowArrow(v_at_u), GrowArrow(u_at_v))
        vec_sum = Vector(u + v, color=RESULT_COLOR)
        sum_label = _vec_label(r"\vec{u}+\vec{v}", RESULT_COLOR, vec_sum.get_end())
        self.play(GrowArrow(vec_sum), Write(sum_label))
        self.wait(1.8)
        self._reset()

    # --- 8. subtracting two vectors ---------------------------------------

    def _subtract_two(self):
        title = self._title("Subtracting two vectors")
        self.play(FadeIn(title))

        u = np.array([3, 1, 0])
        v = np.array([1, 2, 0])
        vec_u = Vector(u, color=VEC_A_COLOR)
        vec_v = Vector(v, color=VEC_B_COLOR)
        u_label = _vec_label(r"\vec{u}", VEC_A_COLOR, vec_u.get_end(), DR)
        v_label = _vec_label(r"\vec{v}", VEC_B_COLOR, vec_v.get_end(), UL)
        self.play(GrowArrow(vec_u), GrowArrow(vec_v), Write(u_label), Write(v_label))
        self.wait(0.4)

        # Method 1: u - v = u + (-v) tip-to-tail
        note1 = self._note(r"\text{Method 1: } \vec{u} - \vec{v} = \vec{u} + (-\vec{v}) \text{ (tip-to-tail)}")
        self.play(FadeIn(note1))
        neg_v = Vector(-v, color=VEC_B_COLOR)
        neg_label = _vec_label(r"-\vec{v}", VEC_B_COLOR, neg_v.get_end(), DL)
        self.play(Transform(vec_v, neg_v), Transform(v_label, neg_label))
        self.wait(0.5)

        moved_mid = (u + (u - v)) / 2
        moved_label = _vec_label(r"-\vec{v}", VEC_B_COLOR, moved_mid, RIGHT)
        self.play(vec_v.animate.shift(u), Transform(v_label, moved_label))

        vec_diff = Vector(u - v, color=RESULT_COLOR)
        diff_label = _vec_label(r"\vec{u}-\vec{v}", RESULT_COLOR, (u - v) / 2, DL)
        self.play(GrowArrow(vec_diff), Write(diff_label))
        self.wait(1.2)

        # Method 2: Shortcut directly connecting tip of v to tip of u
        self.play(FadeOut(vec_v), FadeOut(v_label), FadeOut(moved_label))
        # Restore v at origin
        orig_v = Vector(v, color=VEC_B_COLOR)
        orig_v_label = _vec_label(r"\vec{v}", VEC_B_COLOR, v, UL)
        self.play(GrowArrow(orig_v), Write(orig_v_label))

        note2 = self._note(r"\text{Method 2: Directly connects the tip of } \vec{v} \text{ to the tip of } \vec{u}")
        self.play(FadeOut(note1), FadeIn(note2))

        # Shift the u-v vector arrow to connect tip of v to tip of u
        tip_to_tip = Arrow(v, u, buff=0, color=RESULT_COLOR)
        self.play(Transform(vec_diff, tip_to_tip))
        self.wait(2.0)
        self._reset()

    # --- 9. adding three vectors ------------------------------------------

    def _add_three(self):
        title = self._title("Adding three vectors")
        self.play(FadeIn(title))

        u = np.array([2, 2, 0])
        v = np.array([2, -1, 0])
        w = np.array([1, 2, 0])
        vec_u = Vector(u, color=VEC_A_COLOR)
        self.play(GrowArrow(vec_u))
        vec_v = _tip_to_tail(u, v, VEC_B_COLOR)
        self.play(GrowArrow(vec_v))
        vec_w = _tip_to_tail(u + v, w, VEC_C_COLOR)
        self.play(GrowArrow(vec_w))

        vec_sum = Vector(u + v + w, color=RESULT_COLOR)
        sum_label = _vec_label(r"\vec{u}+\vec{v}+\vec{w}", RESULT_COLOR, vec_sum.get_end())
        self.play(GrowArrow(vec_sum), Write(sum_label))
        self.wait(1.8)
        self._reset()

    # --- 10. summary ------------------------------------------------------

    def _summary(self):
        title = self._title("Summary: Vectors & Operations")
        if self.plane in self.mobjects:
            self.play(FadeOut(self.plane), FadeIn(title))
        else:
            self.play(FadeIn(title))

        note = self._note(
            r"\text{Vectors represent direction and magnitude } \cdot \text{ Visual foundation for linear algebra}"
        )
        self.play(FadeIn(note))

        summary_box = VGroup(
            MathTex(r"\bullet \text{ Vector: } \text{Arrow defined by magnitude and direction; components } v_x, v_y", color=WHITE),
            MathTex(r"\bullet \text{ Zero Vector } \vec{0}: \text{Zero magnitude at origin; additive identity } (\vec{v}+\vec{0}=\vec{v})", color=YELLOW),
            MathTex(r"\bullet \text{ Scalar Multiple } \alpha\vec{v}: \text{Stretches, shrinks, or flips direction along its line}", color=BLUE_B),
            MathTex(r"\bullet \text{ Addition } \vec{u}+\vec{v}: \text{Tip-to-tail placement or Parallelogram diagonal}", color=GREEN_B),
            MathTex(r"\bullet \text{ Subtraction } \vec{u}-\vec{v}: \text{Tip-to-tail with } -\vec{v} \text{ or direct arrow from tip of } \vec{v} \text{ to } \vec{u}", color=RED_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).scale(0.75).shift(UP * 0.3)

        bg = BackgroundRectangle(summary_box, color=BLACK, fill_opacity=0.85, buff=0.25)
        group = VGroup(bg, summary_box)

        self.play(FadeIn(group), run_time=1.5)
        self.wait(3.0)

        self._reset()

