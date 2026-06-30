"""
01 — Vectors: a single, continuous 3Blue1Brown-style tour of vector arithmetic.

This file contains ONE Scene (`Vectors`) that flows through every basic vector
operation in sequence, producing one combined video.

Render (output name set explicitly so it matches the file prefix):

    PYTHONPATH=. manim -qm -o 01_vectors src/concepts/01_vectors.py Vectors

Colour convention (kept consistent across every section):
    u  -> blue   (VEC_A_COLOR)
    v  -> red    (VEC_B_COLOR)
    w  -> teal   (VEC_C_COLOR)
    the final result of a section -> yellow (RESULT_COLOR)
    (intermediate pieces keep their source colour; only the answer turns yellow)

Sections, in order:
    1. A vector
    2. The negative of a vector
    3. A scalar multiple of a vector
    4. Vectors can move freely (equal vectors)
    5. Adding two vectors (slide each, then the parallelogram)
    6. Subtracting two vectors
    7. Adding three vectors
"""
import numpy as np
from manim import *

from src.manim.utils import (
    VEC_A_COLOR,
    VEC_B_COLOR,
    VEC_C_COLOR,
    RESULT_COLOR,
    create_plane,
)


def _vec_label(tex, color, point, direction=UR, buff=0.15):
    """Small MathTex label placed next to a point (e.g. a vector's tip)."""
    return MathTex(tex, color=color).scale(0.8).next_to(point, direction, buff=buff)


def _tip_to_tail(start, vec, color):
    """An arrow representing `vec` drawn starting from `start` (not the origin)."""
    return Arrow(start, np.array(start) + np.array(vec), buff=0, color=color)


class Vectors(Scene):
    """One continuous walkthrough of basic vector operations."""

    def construct(self):
        self.plane = create_plane()
        self.play(Create(self.plane), run_time=1.2)

        self._single_vector()
        self._negative_vector()
        self._scalar_multiple()
        self._equal_vectors()
        self._add_two()
        self._subtract_two()
        self._add_three()
        self.wait(1)

    # --- helpers shared by the sections ------------------------------------

    def _title(self, text):
        """A readable section caption pinned to the top edge."""
        caption = Text(text, font_size=32).to_edge(UP)
        caption.add_background_rectangle(color=BLACK, opacity=0.7, buff=0.12)
        return caption

    def _note(self, text):
        """A smaller explanatory caption pinned to the bottom edge."""
        note = Text(text, font_size=24).to_edge(DOWN)
        note.add_background_rectangle(color=BLACK, opacity=0.7, buff=0.12)
        return note

    def _reset(self):
        """Fade out everything except the persistent grid before the next section."""
        leftovers = [m for m in self.mobjects if m is not self.plane]
        if leftovers:
            self.play(*[FadeOut(m) for m in leftovers])

    # --- 1. a vector -------------------------------------------------------

    def _single_vector(self):
        title = self._title("A vector")
        self.play(FadeIn(title))

        coord = np.array([3, 2, 0])
        tail = Dot(ORIGIN, color=WHITE)
        v = Vector(coord, color=VEC_B_COLOR)
        label = MathTex(r"\vec{v} = \begin{bmatrix} 3 \\ 2 \end{bmatrix}", color=VEC_B_COLOR)
        label.scale(0.8).next_to(v.get_end(), RIGHT, buff=0.25)

        self.play(FadeIn(tail), GrowArrow(v))
        self.play(Write(label))
        note = self._note("Tail at the origin  •  length = magnitude  •  tip points in its direction")
        self.play(FadeIn(note))
        self.wait(1.8)
        self._reset()

    # --- 2. negative of a vector ------------------------------------------

    def _negative_vector(self):
        title = self._title("Negative of a vector")
        self.play(FadeIn(title))

        coord = np.array([3, 2, 0])
        v = Vector(coord, color=VEC_B_COLOR)
        v_label = MathTex(r"\vec{v} = \begin{bmatrix} 3 \\ 2 \end{bmatrix}", color=VEC_B_COLOR)
        v_label.scale(0.8).next_to(v.get_end(), RIGHT, buff=0.25)
        self.play(GrowArrow(v), Write(v_label))

        neg = Vector(-coord, color=RESULT_COLOR)
        neg_label = MathTex(r"-\vec{v} = \begin{bmatrix} -3 \\ -2 \end{bmatrix}", color=RESULT_COLOR)
        neg_label.scale(0.8).next_to(neg.get_end(), LEFT, buff=0.25)
        self.play(TransformFromCopy(v, neg), Write(neg_label))
        note = self._note("Same length, opposite direction")
        self.play(FadeIn(note))
        self.wait(1.8)
        self._reset()

    # --- 4. vectors can move freely (equal vectors) -----------------------

    def _equal_vectors(self):
        title = self._title("Vectors can move freely")
        self.play(FadeIn(title))

        direction = np.array([2, 1, 0])
        arrow = Vector(direction, color=VEC_B_COLOR)
        self.play(GrowArrow(arrow))
        note = self._note("Same magnitude and direction = the same vector, wherever it sits")
        self.play(FadeIn(note))

        shifts = [np.array([-3, 1, 0]), np.array([1, -3, 0]), np.array([-4, -2, 0])]
        copies = [arrow.copy() for _ in shifts]
        self.play(*[c.animate.shift(s) for c, s in zip(copies, shifts)])
        self.wait(1.8)
        self._reset()

    # --- 5. adding two vectors --------------------------------------------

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

        # (a) slide v to the tip of u, then back.
        note1 = self._note("Slide v to the tip of u…")
        self.play(FadeIn(note1))
        v_copy = vec_v.copy()
        self.play(v_copy.animate.shift(u))
        self.wait(0.5)
        self.play(v_copy.animate.shift(-u))
        self.play(FadeOut(v_copy), FadeOut(note1))

        # (b) slide u to the tip of v, then back.
        note2 = self._note("…or slide u to the tip of v")
        self.play(FadeIn(note2))
        u_copy = vec_u.copy()
        self.play(u_copy.animate.shift(v))
        self.wait(0.5)
        self.play(u_copy.animate.shift(-v))
        self.play(FadeOut(u_copy), FadeOut(note2))

        # (c) both together -> the parallelogram, whose diagonal is u + v.
        note3 = self._note("Both meet at the same tip — the parallelogram rule")
        self.play(FadeIn(note3))
        v_at_u = Arrow(u, u + v, buff=0, color=VEC_B_COLOR).set_opacity(0.55)
        u_at_v = Arrow(v, v + u, buff=0, color=VEC_A_COLOR).set_opacity(0.55)
        self.play(GrowArrow(v_at_u), GrowArrow(u_at_v))
        vec_sum = Vector(u + v, color=RESULT_COLOR)
        sum_label = _vec_label(r"\vec{u}+\vec{v}", RESULT_COLOR, vec_sum.get_end())
        self.play(GrowArrow(vec_sum), Write(sum_label))
        self.wait(1.8)
        self._reset()

    # --- 6. subtracting two vectors ---------------------------------------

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

        # u - v = u + (-v): flip v to -v. It stays red because it is still v, negated.
        note1 = self._note("u - v = u + (-v)")
        self.play(FadeIn(note1))
        neg_v = Vector(-v, color=VEC_B_COLOR)
        neg_label = _vec_label(r"-\vec{v}", VEC_B_COLOR, neg_v.get_end(), DL)
        self.play(Transform(vec_v, neg_v), Transform(v_label, neg_label))
        self.wait(0.5)

        # slide -v so its tail sits at the tip of u (tip-to-tail).
        note2 = self._note("Lay -v tip-to-tail on u")
        self.play(FadeOut(note1), FadeIn(note2))
        # label the slid -v at the midpoint of its shaft, pushed right, so it
        # never collides with the u-v label that lands on the same tip.
        moved_mid = (u + (u - v)) / 2
        moved_label = _vec_label(r"-\vec{v}", VEC_B_COLOR, moved_mid, RIGHT)
        self.play(vec_v.animate.shift(u), Transform(v_label, moved_label))

        # the resultant from the origin to the new tip is u - v (blue u + red -v).
        vec_diff = Vector(u - v, color=RESULT_COLOR)
        # place the u-v label along its own shaft (below-left), away from the -v tip.
        diff_label = _vec_label(r"\vec{u}-\vec{v}", RESULT_COLOR, (u - v) / 2, DL)
        self.play(GrowArrow(vec_diff), FadeOut(note2), Write(diff_label))
        self.wait(1.8)
        self._reset()

    # --- 7. adding three vectors ------------------------------------------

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

    # --- 3. scalar multiple -----------------------------------------------

    def _scalar_multiple(self):
        title = self._title("A scalar multiple of a vector")
        self.play(FadeIn(title))

        base = np.array([2, 1, 0])
        v_label = _vec_label(r"\vec{v}", VEC_B_COLOR, base)
        intro = Vector(base, color=VEC_B_COLOR)
        self.play(GrowArrow(intro), Write(v_label))
        self.wait(0.5)
        self.play(FadeOut(v_label))

        # A live scaling factor k drives the vector continuously. v stays red the
        # whole time — scaling never changes its colour, only its length/direction.
        k = ValueTracker(1.0)

        def scaled_vector():
            vec = k.get_value() * base
            if np.linalg.norm(vec) < 1e-3:      # avoid a zero-length arrow at k=0
                return Dot(ORIGIN, color=VEC_B_COLOR)
            return Vector(vec, color=VEC_B_COLOR)

        vec = always_redraw(scaled_vector)

        # bottom readout: the scaling factor, free-flowing as k changes, times v.
        number = DecimalNumber(
            k.get_value(), num_decimal_places=2, include_sign=True, color=VEC_B_COLOR
        )
        number.add_updater(lambda m: m.set_value(k.get_value()))
        suffix = MathTex(r"\cdot\,\vec{v}", color=VEC_B_COLOR)
        readout = VGroup(number, suffix).arrange(RIGHT, buff=0.12).to_edge(DOWN)
        bg = BackgroundRectangle(readout, color=BLACK, fill_opacity=0.7, buff=0.14)
        suffix.add_updater(lambda m: m.next_to(number, RIGHT, buff=0.12))

        self.remove(intro)
        self.add(vec, bg, readout)

        # a few examples: stretch, shrink, flip, stretch-flipped, then back to 1.
        for target in [2.0, 3.0, 0.5, -1.0, -2.0, 1.0]:
            self.play(k.animate.set_value(target), run_time=1.4)
            self.wait(0.4)

        number.clear_updaters()
        suffix.clear_updaters()
        self.wait(1.2)
        self._reset()
