"""
02 — Linear combinations: how scaling and adding non-zero vectors fills space.

This file contains ONE Scene (`LinearCombinations`) that flows through the idea
in three stages, producing one combined video.

Render:

    ./render.sh src/concepts/02_linear_combinations.py LinearCombinations

Symbol convention (shared across the project):
    vectors   -> u, v, w
    constants -> alpha, beta, gamma
Colour convention:
    u -> blue (VEC_A_COLOR), v -> red (VEC_B_COLOR)
    a moving multiple of a vector keeps its colour (scaling never recolours it)
    the line a single vector sweeps out -> a dim version of that vector's colour
    a two-vector combination point -> yellow (RESULT_COLOR)

Reuses the shared animation templates in src/manim/utils.py so recurring ideas
(scalar sweep + live readout, combination arrows, column-vector labels, full
lines) look and behave identically across concepts and are written once.

Sections, in order:
    1. Linear combinations of a non-zero vector -> a line
    2. Linear combinations of two non-zero vectors -> the whole plane
    3. Two non-zero vectors on the same line -> the same line
"""
import numpy as np
from manim import *

from src.manim.utils import (
    VEC_A_COLOR,
    VEC_B_COLOR,
    RESULT_COLOR,
    create_plane,
    moving_scaled_vector,
    combination_parts,
    coeff_readout,
    labeled_vector,
    line_through,
)

DIM_RED = RED_E     # the line swept out by a red vector (v family)
DIM_BLUE = BLUE_E   # the line swept out by a blue vector (u family)


class LinearCombinations(Scene):
    """One continuous walkthrough of linear combinations."""

    def construct(self):
        self.plane = create_plane()
        self.play(Create(self.plane), run_time=1.2)

        self._span_one()
        self._span_two()
        self._collinear()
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
        """A LaTeX note pinned to the bottom edge (so vectors show with arrows)."""
        lines = VGroup(*[MathTex(line) for line in tex_lines]).arrange(DOWN, buff=0.18)
        lines.scale(scale).to_edge(DOWN)
        if lines.width > 12.5:
            lines.scale_to_fit_width(12.5)
        lines.add_background_rectangle(color=BLACK, opacity=0.7, buff=0.12)
        return lines

    def _examples_then_line(self, point_fn, set_fn, samples, line, caption=None,
                            run_time=1.0, dot_color=RESULT_COLOR, dot_radius=0.07):
        """The shared teaching rhythm used everywhere a set of combinations reveals
        a line: first step through several EXAMPLES (dropping a dot at each so the
        viewer sees the shape emerge), THEN draw the line those dots fell on, and
        only THEN reveal the caption.

        point_fn():  returns the current combination point (np array).
        set_fn(s):   returns the animations that move the live combination to `s`.
        samples:     values fed one-by-one to set_fn (the 6-7 examples).
        """
        dots = VGroup()
        for s in samples:
            self.play(*set_fn(s), run_time=run_time)
            d = Dot(point_fn(), color=dot_color, radius=dot_radius)
            dots.add(d)
            self.add(d)
            self.wait(0.12)
        self.play(Create(line), run_time=1.2)
        if caption is not None:
            self.play(FadeIn(caption))
        return dots

    def _line_from_multiples(self, base, color, line_color, expr_tex, symbol_tex,
                             samples, caption=None, static=None):
        """Single-vector case of `_examples_then_line`: ride alpha*base through the
        example multiples (with a live readout), THEN draw the line, THEN caption.

        Retains static as a dimmed reference arrow (opacity 0.35) while rider sweeps.
        Returns (line, extras) where extras is a VGroup the caller fades later.
        """
        t = ValueTracker(0.0)
        rider = moving_scaled_vector(base, t, color)
        readout, numbers = coeff_readout(expr_tex, color, [(symbol_tex, t, color)])
        
        static_ref = None
        if static is not None:
            static_ref = static.copy().set_opacity(0.35)
            self.add(static_ref)
        self.add(rider, readout)

        line = line_through(ORIGIN, base / np.linalg.norm(base), line_color, stroke_width=4)
        dots = self._examples_then_line(
            lambda: t.get_value() * base,
            lambda s: [t.animate.set_value(s)],
            samples, line, caption,
        )
        rider.clear_updaters()
        for n in numbers:
            n.clear_updaters()
        
        extras = VGroup(rider, readout, dots)
        if static_ref is not None:
            extras.add(static_ref)
        return line, extras

    def _reset(self):
        """Fade out everything except the persistent grid before the next section."""
        leftovers = [m for m in self.mobjects if m is not self.plane]
        if leftovers:
            self.play(*[FadeOut(m) for m in leftovers])

    # --- 1. linear combinations of one vector -> point vs line -------------

    def _span_one(self):
        title = self._title("Linear Combinations of One Vector")
        self.play(FadeIn(title))

        # Edge Case: Zero Vector
        zero_note = self._note(
            r"\text{Edge case: If } \vec{v} = \vec{0} \text{, all multiples } \alpha\vec{0} = \vec{0} \text{ stay at the Origin (a single 0D point)}"
        )
        zero_dot = Dot(ORIGIN, color=RESULT_COLOR, radius=0.1)
        self.play(FadeIn(zero_note), FadeIn(zero_dot))
        self.wait(1.5)
        self.play(FadeOut(zero_note), FadeOut(zero_dot))

        caption = self._note(
            r"\text{All scalar multiples of a non-zero vector } \vec{v}"
            r" \text{ form the line through } \vec{v}",
            r"\text{Note: the line passes through the Origin}",
        )

        # 6-7 example multiples per orientation; the caption only appears once,
        # the first time the line is revealed.
        samples = [-2.0, -1.5, -0.5, 0.5, 1.0, 1.5, 2.0]
        examples = [
            (np.array([2.0, 1.0, 0.0]), caption),   # a slanted line
            (np.array([2.0, 0.0, 0.0]), None),       # lies along the x-axis
            (np.array([0.0, 2.0, 0.0]), None),       # lies along the y-axis
        ]
        for base, cap in examples:
            v, v_label = labeled_vector(base, r"\vec{v}", VEC_B_COLOR, direction=RIGHT)
            self.play(GrowArrow(v), Write(v_label))
            self.wait(0.3)

            line, extras = self._line_from_multiples(
                base, VEC_B_COLOR, DIM_RED, r"\alpha\vec{v}", r"\alpha",
                samples, caption=cap, static=v,
            )
            self.play(FadeOut(v), FadeOut(v_label), FadeOut(extras), FadeOut(line))

        self._reset()
    # --- 2. linear combinations of two non-zero vectors -> the plane -------

    def _span_two(self):
        title = self._title("Linear Combinations of two non-zero Vectors")
        self.play(FadeIn(title))

        u = np.array([2.0, 1.0, 0.0])
        v = np.array([-1.0, 1.0, 0.0])
        u_dir = u / np.linalg.norm(u)
        v_dir = v / np.linalg.norm(v)

        vec_u, u_label = labeled_vector(u, r"\vec{u}", VEC_A_COLOR, direction=UR)
        vec_v, v_label = labeled_vector(v, r"\vec{v}", VEC_B_COLOR, direction=UL)
        self.play(GrowArrow(vec_u), GrowArrow(vec_v), Write(u_label), Write(v_label))
        self.wait(0.6)

        # a shared set of example multiples for both single-vector reveals.
        samples = [-2.0, -1.5, -0.5, 0.5, 1.0, 1.5, 2.0]

        # 1. examples of alpha*u first, THEN the line, THEN the caption.
        note = self._note(
            r"\text{All multiples } \alpha\vec{u} \text{ form the line through } \vec{u}"
        )
        u_line, u_extras = self._line_from_multiples(
            u, VEC_A_COLOR, DIM_BLUE, r"\alpha\vec{u}", r"\alpha",
            samples, caption=note, static=vec_u,
        )
        self.play(FadeOut(u_extras))

        # 2. examples of beta*v first, THEN the line, THEN the caption.
        note2 = self._note(
            r"\text{All multiples } \beta\vec{v} \text{ form the line through } \vec{v}"
        )
        self.play(FadeOut(note))
        v_line, v_extras = self._line_from_multiples(
            v, VEC_B_COLOR, DIM_RED, r"\beta\vec{v}", r"\beta",
            samples, caption=note2, static=vec_v,
        )
        self.play(FadeOut(v_extras), FadeOut(u_label), FadeOut(v_label))

        # 3. fix a coefficient at 1 -> a line parallel to the other vector.
        note3 = self._note(
            r"\vec{u} + \beta\vec{v} \text{ is parallel to } \vec{v}, \quad"
            r" \alpha\vec{u} + \vec{v} \text{ is parallel to } \vec{u}"
        )
        self.play(FadeOut(note2), FadeIn(note3))
        l_u1 = line_through(u, v_dir, DIM_RED)
        l_v1 = line_through(v, u_dir, DIM_BLUE)
        self.play(Create(l_u1), Create(l_v1))

        # 4. the same with the coefficient at 2 -> more parallel lines.
        note4 = self._note(
            r"\text{The same for } 2\vec{u} \text{ and } 2\vec{v}"
            r" \;-\; \text{more parallel lines}"
        )
        l_u2 = line_through(2 * u, v_dir, DIM_RED)
        l_v2 = line_through(2 * v, u_dir, DIM_BLUE)
        self.play(FadeOut(note3), FadeIn(note4), Create(l_u2), Create(l_v2))

        # 5. the full family of parallel lines tiles the plane.
        note5 = self._note(
            r"\text{Every choice of } \alpha,\beta \text{ lands on one of these"
            r" parallel lines}"
        )
        self.play(FadeOut(note4), FadeIn(note5))
        extra = VGroup()
        for k in (-2, -1, 3):
            extra.add(line_through(k * u, v_dir, DIM_RED))
            extra.add(line_through(k * v, u_dir, DIM_BLUE))
        self.play(Create(extra), run_time=1.5)
        lattice = VGroup(u_line, v_line, l_u1, l_v1, l_u2, l_v2, extra)

        # 6. instead of dragging, jump to a handful of points to show reach.
        note6 = self._note(
            r"\text{So } \alpha\vec{u} + \beta\vec{v}"
            r" \text{ can reach every point in the plane}"
        )
        self.play(
            FadeOut(note5), FadeIn(note6),
            FadeOut(vec_u), FadeOut(vec_v),
            lattice.animate.set_opacity(0.25),
        )

        alpha = ValueTracker(0.0)
        beta = ValueTracker(0.0)
        au, bv, point = combination_parts(u, v, alpha, beta)
        readout, numbers = coeff_readout(
            r"\alpha\vec{u}+\beta\vec{v}", RESULT_COLOR,
            [(r"\alpha", alpha, VEC_A_COLOR), (r"\beta", beta, VEC_B_COLOR)],
        )
        self.add(au, bv, point, readout)

        # M = [u | v]; solve M [alpha, beta]^T = target for each chosen point.
        m_inv = np.array([[1.0, 1.0], [-1.0, 2.0]]) / 3.0
        targets = [[3, 1], [-2, 3], [-3, -2], [1, -3], [4, 2], [-4, 1], [2, -2], [0, 3]]
        dots = VGroup()
        for px, py in targets:
            ab = m_inv @ np.array([px, py], dtype=float)
            self.play(alpha.animate.set_value(ab[0]),
                      beta.animate.set_value(ab[1]), run_time=1.0)
            d = Dot([px, py, 0.0], color=RESULT_COLOR, radius=0.06)
            dots.add(d)
            self.add(d)
            self.wait(0.15)
        self.wait(0.8)

        for m in (au, bv, point, *numbers):
            m.clear_updaters()
        self._reset()

    # --- 3. two non-zero vectors on the same line -> the same line ---------

    def _collinear(self):
        title = self._title("Linear Combinations of two non-zero Vectors on the same Line")
        self.play(FadeIn(title))

        u = np.array([2.0, 1.0, 0.0])
        v = np.array([-3.0, -1.5, 0.0])   # v = -1.5 u : same line, different length
        vec_u, u_label = labeled_vector(u, r"\vec{u}", VEC_A_COLOR, direction=UR)
        vec_v, v_label = labeled_vector(v, r"\vec{v}", VEC_B_COLOR, direction=DL)
        self.play(GrowArrow(vec_u), GrowArrow(vec_v), Write(u_label), Write(v_label))
        self.wait(0.6)

        note1 = self._note(
            r"\text{What if } \vec{u} \text{ and } \vec{v} \text{ lie on the same line?}"
        )
        self.play(FadeIn(note1))

        # Take several combinations FIRST — no line drawn, no claim made yet.
        alpha = ValueTracker(0.0)
        beta = ValueTracker(0.0)
        au, bv, point = combination_parts(u, v, alpha, beta)
        readout, numbers = coeff_readout(
            r"\alpha\vec{u}+\beta\vec{v}", RESULT_COLOR,
            [(r"\alpha", alpha, VEC_A_COLOR), (r"\beta", beta, VEC_B_COLOR)],
        )
        self.play(FadeOut(u_label), FadeOut(v_label), FadeOut(vec_u), FadeOut(vec_v))
        self.add(au, bv, point, readout)

        # examples first, THEN the line they all fell on (same shared routine).
        line = line_through(ORIGIN, u / np.linalg.norm(u), DIM_RED, stroke_width=4)
        combos = [(1, 1), (2, 1), (1, -1), (-1, 1), (0.5, -0.5), (-0.5, 0.5)]
        self._examples_then_line(
            lambda: alpha.get_value() * u + beta.get_value() * v,
            lambda s: [alpha.animate.set_value(s[0]), beta.animate.set_value(s[1])],
            combos, line, caption=None, run_time=1.1,
        )

        # and only now state the fact.
        note2 = self._note(
            r"\alpha\vec{u} + \beta\vec{v} \text{ always stays on that same line}"
        )
        self.play(FadeOut(note1), FadeIn(note2))
        for a, b in [(1.5, -1), (-1.5, 1), (0.5, 1)]:
            self.play(alpha.animate.set_value(a), beta.animate.set_value(b), run_time=1.2)

        note3 = self._note(
            r"\text{If two non-zero vectors lie on the same line,}",
            r"\text{their linear combinations fill only that line}",
        )
        self.play(FadeOut(note2), FadeIn(note3))
        self.wait(1.5)

        for m in (au, bv, point, *numbers):
            m.clear_updaters()
        self._reset()

    # --- 4. summary --------------------------------------------------------

    def _summary(self):
        title = self._title("Summary: Linear Combinations")
        if self.plane in self.mobjects:
            self.play(FadeOut(self.plane), FadeIn(title))
        else:
            self.play(FadeIn(title))

        note = self._note(
            r"\text{Linear Combinations } \alpha\vec{u} + \beta\vec{v} \cdot \text{ Scaling and adding vectors to reach space}"
        )
        self.play(FadeIn(note))

        summary_box = VGroup(
            MathTex(r"\bullet \text{ Linear Combination: } \text{Scaling and adding vectors } \alpha\vec{u} + \beta\vec{v}", color=WHITE),
            MathTex(r"\bullet \text{ Zero Vector } \vec{v} = \vec{0}: \text{Multiples } \alpha\vec{0} = \vec{0} \text{ stay at origin (single point)}", color=YELLOW),
            MathTex(r"\bullet \text{ 1 Non-Zero Vector } \vec{v}: \text{Multiples } \alpha\vec{v} \text{ sweep out a line through origin}", color=BLUE_B),
            MathTex(r"\bullet \text{ 2 Non-Collinear Vectors } \vec{u}, \vec{v}: \text{Linear combinations tile the entire 2D plane}", color=GREEN_B),
            MathTex(r"\bullet \text{ 2 Collinear Vectors } \vec{u}, \vec{v}: \text{Combinations remain constrained to the same line}", color=RED_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).scale(0.75).shift(UP * 0.3)

        bg = BackgroundRectangle(summary_box, color=BLACK, fill_opacity=0.85, buff=0.25)
        group = VGroup(bg, summary_box)

        self.play(FadeIn(group), run_time=1.5)
        self.wait(3.0)

        self._reset()

