"""
04 — Vector Spaces & Subspaces: Real spaces R^n, vector space definition, examples, counter-examples, subspaces of R^2, union, intersection, and summary.

This file contains ONE Scene (`VectorSpacesAndSubspaces`) that flows through the concept
in 9 explicit sections following 3Blue1Brown pedagogical visual aesthetics:

1. Real Spaces (R, R^2, R^3 ... R^n as coordinate spaces)
2. Definition of a Vector Space (Intuitive 3-step definition)
3. Examples of Vector Spaces (Dynamic vector sampling, origin-aligned additions, scalar sweeps)
4. Counter Examples (Interactive Question-Pause-Answer rhythm with dynamic failure sweeps)
5. Subspaces of a Vector Space (Non-empty subset S of a Vector Space V)
6. All Possible Subspaces of R^2
7. Union of Subspaces (Fails addition closure)
8. Intersection of Subspaces (Valid Subspace)
9. Summary (Series-wide recap on dark background)

Render:
    ./render.sh src/concepts/04_vector_spaces_and_subspaces.py VectorSpacesAndSubspaces
"""
import numpy as np
from manim import *

from src.manim.utils import (
    VEC_A_COLOR,
    VEC_B_COLOR,
    VEC_C_COLOR,
    RESULT_COLOR,
    create_plane,
    labeled_vector,
    line_through,
    moving_scaled_vector,
)

DIM_RED = RED_E     # line swept out by red vector
DIM_BLUE = BLUE_E   # line swept out by blue vector


class VectorSpacesAndSubspaces(Scene):
    """One continuous walkthrough of Vector Spaces and Subspaces across 9 sections."""

    def construct(self):
        self.plane = create_plane()

        self._real_spaces()                     # 1. Real Spaces (Grid hidden)
        self._vector_space_definition()          # 2. Definition of a Vector Space (Grid hidden)
        self._vector_space_examples()            # 3. Examples: Dynamic vector sampling & origin alignment
        self._vector_space_counterexamples()     # 4. Counter Examples (Interactive rhythm)
        self._subspace_introduction()            # 5. Introduce Subspace S subset V (Grid hidden)
        self._subspaces_of_r2()                  # 6. All possible Subspaces of R^2 (Grid on)
        self._union_of_subspaces()               # 7. Union of Subspaces (Grid on)
        self._intersection_of_subspaces()        # 8. Intersection of Subspaces (Grid on)
        self._summary()                          # 9. Final Summary (Grid hidden)
        self.wait(1)

    # --- helpers shared by sections ----------------------------------------

    def _title(self, text):
        """A readable section caption pinned to the top edge."""
        safe_text = text.replace("&", r"\&") if ("&" in text and r"\&" not in text) else text
        if any(tok in safe_text for tok in ["\\", "$", "_", "^", "{", "}"]):
            caption = MathTex(safe_text, font_size=34).to_edge(UP)
        else:
            caption = Text(text, font_size=30).to_edge(UP)
        caption.add_background_rectangle(color=BLACK, opacity=0.85, buff=0.12)
        return caption

    def _note(self, *tex_lines, scale=0.7):
        """A LaTeX note pinned to the bottom edge."""
        lines = VGroup(*[MathTex(line) for line in tex_lines]).arrange(DOWN, buff=0.18)
        lines.scale(scale).to_edge(DOWN)
        if lines.width > 12.5:
            lines.scale_to_fit_width(12.5)
        lines.add_background_rectangle(color=BLACK, opacity=0.85, buff=0.12)
        return lines

    def _reset(self, keep_plane=False):
        """Fade out non-grid mobjects before the next section."""
        leftovers = [m for m in self.mobjects if m is not self.plane]
        if leftovers:
            self.play(*[FadeOut(m) for m in leftovers])
        if not keep_plane and self.plane in self.mobjects:
            self.play(FadeOut(self.plane))

    def _ensure_plane(self):
        """Ensure grid plane is visible for geometric sections."""
        if self.plane not in self.mobjects:
            self.play(FadeIn(self.plane), run_time=1.0)

    # --- 1. Real Spaces: R, R^2, R^3 ... R^n (Grid Hidden) -------------------

    def _real_spaces(self):
        title = self._title(r"\text{Real Spaces: } \mathbb{R}, \mathbb{R}^2, \mathbb{R}^3 \dots \mathbb{R}^n")
        self.play(FadeIn(title))

        note = self._note(
            r"\text{Spaces of real numbers: 1D line, 2D coordinate plane, 3D space, and general } n\text{-tuples}"
        )
        self.play(FadeIn(note))

        box = VGroup(
            MathTex(r"\bullet \; \mathbb{R} \text{ : 1D Real line of scalars } x \in \mathbb{R}", color=WHITE),
            MathTex(r"\bullet \; \mathbb{R}^2 = \left\{ \begin{bmatrix} x \\ y \end{bmatrix} \;\middle|\; x, y \in \mathbb{R} \right\} \text{ : 2D Coordinate plane}", color=YELLOW),
            MathTex(r"\bullet \; \mathbb{R}^3 = \left\{ \begin{bmatrix} x \\ y \\ z \end{bmatrix} \;\middle|\; x, y, z \in \mathbb{R} \right\} \text{ : 3D Physical space}", color=VEC_A_COLOR),
            MathTex(r"\bullet \; \mathbb{R}^n = \left\{ \begin{bmatrix} x_1 \\ \vdots \\ x_n \end{bmatrix} \;\middle|\; x_i \in \mathbb{R} \right\} \text{ : } n\text{-dimensional coordinate space}", color=VEC_C_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).scale(0.75).shift(UP * 0.1)

        bg = BackgroundRectangle(box, color=BLACK, fill_opacity=0.9, buff=0.2)
        group = VGroup(bg, box)

        self.play(FadeIn(group), run_time=1.4)
        self.wait(3.0)

        self._reset()

    # --- 2. Definition of a Vector Space (Grid Hidden) ----------------------

    def _vector_space_definition(self):
        title = self._title(r"\text{Definition of a Vector Space}")
        self.play(FadeIn(title))

        note = self._note(
            r"\text{A Vector Space } V \text{ is any set of vectors satisfying these 3 intuitive rules:}"
        )
        self.play(FadeIn(note))

        def_box = VGroup(
            MathTex(r"\text{Intuitive 3-Step Definition of a Vector Space } V:", color=YELLOW),
            MathTex(r"1.\; \vec{0} \in V \quad \text{(Contains the Zero Vector / Origin)}", color=WHITE),
            MathTex(r"2.\; \vec{u}, \vec{v} \in V \implies \vec{u} + \vec{v} \in V \quad \text{(Closed under Vector Addition)}", color=GREEN_B),
            MathTex(r"3.\; \vec{v} \in V, c \in \mathbb{R} \implies c\vec{v} \in V \quad \text{(Closed under Scalar Multiplication)}", color=BLUE_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).scale(0.78).shift(UP * 0.1)

        bg = BackgroundRectangle(def_box, color=BLACK, fill_opacity=0.9, buff=0.2)
        group = VGroup(bg, def_box)

        self.play(FadeIn(group), run_time=1.5)
        self.wait(3.5)

        self._reset()

    # --- 3. Examples: Dynamic Vector Sampling & Origin Alignment -------------

    def _vector_space_examples(self):
        title = self._title(r"\text{Examples of Vector Spaces}")
        self.play(FadeIn(title))

        # =====================================================================
        # EXAMPLE 1: Zero Vector Space Z = {0} (0D Point)
        # =====================================================================
        note1 = self._note(
            r"\text{Example 1: Zero Vector Space } Z = \{ \vec{0} \} \quad (0\text{D Point})"
        )
        self.play(FadeIn(note1))

        dot_origin = Dot(ORIGIN, color=RESULT_COLOR, radius=0.14)
        lbl_z = MathTex(r"Z = \{ \vec{0} \}", color=RESULT_COLOR).scale(0.85).next_to(ORIGIN, UR, buff=0.2)
        lbl_z_bg = BackgroundRectangle(lbl_z, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(FadeIn(dot_origin), FadeIn(VGroup(lbl_z_bg, lbl_z)))

        r1_z = MathTex(r"1.\; \vec{0} \in Z \quad \checkmark \text{ (Origin present)}", color=WHITE).scale(0.75).to_corner(UL).shift(DOWN * 0.7)
        r1_z_bg = BackgroundRectangle(r1_z, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r1_z_bg, r1_z)))
        self.wait(1.8)

        r2_z = MathTex(r"2.\; \vec{0}+\vec{0}=\vec{0} \in Z \quad \checkmark \text{ (Addition closed)}", color=GREEN_B).scale(0.75).to_corner(UL).shift(DOWN * 1.3)
        r2_z_bg = BackgroundRectangle(r2_z, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r2_z_bg, r2_z)))
        self.wait(1.8)

        c_z = ValueTracker(1.0)
        dot_sweep = always_redraw(lambda: Dot(c_z.get_value() * ORIGIN, color=RESULT_COLOR, radius=0.14))
        self.add(dot_sweep)

        r3_z = MathTex(r"3.\; c\vec{0} = \vec{0} \in Z \quad \checkmark \text{ (Scaling closed)}", color=BLUE_B).scale(0.75).to_corner(UL).shift(DOWN * 1.9)
        r3_z_bg = BackgroundRectangle(r3_z, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r3_z_bg, r3_z)))
        self.play(c_z.animate.set_value(-2.5), run_time=1.0)
        self.play(c_z.animate.set_value(2.5), run_time=1.0)
        self.wait(1.8)

        conc_z = MathTex(r"\therefore Z = \{ \vec{0} \} \text{ IS a valid 0D Vector Space! } \checkmark", color=YELLOW).scale(0.8).to_corner(UR).shift(DOWN * 0.7)
        conc_z_bg = BackgroundRectangle(conc_z, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(conc_z_bg, conc_z)))
        self.wait(2.2)

        self.play(FadeOut(dot_origin), FadeOut(dot_sweep), FadeOut(VGroup(lbl_z_bg, lbl_z)),
                  FadeOut(VGroup(r1_z_bg, r1_z)), FadeOut(VGroup(r2_z_bg, r2_z)),
                  FadeOut(VGroup(r3_z_bg, r3_z)), FadeOut(VGroup(conc_z_bg, conc_z)), FadeOut(note1))

        # =====================================================================
        # EXAMPLE 2: 1D Real Line Space R (1D Line)
        # =====================================================================
        note2 = self._note(
            r"\text{Example 2: 1D Real Line Space } \mathbb{R} \quad (1\text{D Line})"
        )
        self.play(FadeIn(note2))

        axis_line = line_through(ORIGIN, RIGHT, DIM_BLUE, stroke_width=4)
        lbl_r = MathTex(r"\mathbb{R} \text{ (1D Line Space)}", color=BLUE_B).scale(0.85).next_to(np.array([3, 0, 0]), UP)
        lbl_r_bg = BackgroundRectangle(lbl_r, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(Create(axis_line), FadeIn(VGroup(lbl_r_bg, lbl_r)))

        r1_r = MathTex(r"1.\; 0 \in \mathbb{R} \quad \checkmark \text{ (Origin on line)}", color=WHITE).scale(0.75).to_corner(UL).shift(DOWN * 0.7)
        r1_r_bg = BackgroundRectangle(r1_r, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r1_r_bg, r1_r)))
        self.wait(1.8)

        r2_r = MathTex(r"2.\; u+v \in \mathbb{R} \quad \checkmark \text{ (Testing multiple vector additions along line:)}", color=GREEN_B).scale(0.75).to_corner(UL).shift(DOWN * 1.3)
        r2_r_bg = BackgroundRectangle(r2_r, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r2_r_bg, r2_r)))

        sample_pairs_1d = [
            (np.array([1.5, 0, 0]), np.array([1.0, 0, 0])),
            (np.array([-1.0, 0, 0]), np.array([2.5, 0, 0])),
            (np.array([-1.5, 0, 0]), np.array([-1.0, 0, 0])),
        ]

        for u_val, v_val in sample_pairs_1d:
            u_arr = Arrow(ORIGIN, u_val, buff=0, color=VEC_A_COLOR, stroke_width=5)
            v_arr = Arrow(ORIGIN, v_val, buff=0, color=VEC_B_COLOR, stroke_width=5)
            v_shifted = Arrow(u_val, u_val + v_val, buff=0, color=VEC_B_COLOR, stroke_width=3)
            sum_arr = Arrow(ORIGIN, u_val + v_val, buff=0, color=RESULT_COLOR, stroke_width=6)

            pair_group = VGroup(u_arr, v_arr, v_shifted, sum_arr)
            self.play(GrowArrow(u_arr), GrowArrow(v_arr), run_time=0.8)
            self.play(Create(v_shifted), GrowArrow(sum_arr), run_time=0.8)
            self.wait(0.6)
            self.play(FadeOut(pair_group), run_time=0.5)

        self.wait(1.8)

        r3_r = MathTex(r"3.\; c\cdot v \in \mathbb{R} \quad \checkmark \text{ (Scalar multiplication sweep along line:)}", color=BLUE_B).scale(0.75).to_corner(UL).shift(DOWN * 1.9)
        r3_r_bg = BackgroundRectangle(r3_r, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r3_r_bg, r3_r)))

        c_1d = ValueTracker(1.0)
        base_1d = np.array([1.5, 0, 0])
        moving_v_1d = moving_scaled_vector(base_1d, c_1d, VEC_B_COLOR)
        self.add(moving_v_1d)

        self.play(c_1d.animate.set_value(2.2), run_time=1.0)
        self.play(c_1d.animate.set_value(-2.0), run_time=1.2)
        self.play(c_1d.animate.set_value(1.0), run_time=0.8)
        self.wait(1.8)

        self.remove(moving_v_1d)

        conc_r = MathTex(r"\therefore \mathbb{R} \text{ IS a valid 1D Vector Space! } \checkmark", color=YELLOW).scale(0.8).to_corner(UR).shift(DOWN * 0.7)
        conc_r_bg = BackgroundRectangle(conc_r, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(conc_r_bg, conc_r)))
        self.wait(2.2)

        self.play(FadeOut(axis_line), FadeOut(VGroup(lbl_r_bg, lbl_r)),
                  FadeOut(VGroup(r1_r_bg, r1_r)), FadeOut(VGroup(r2_r_bg, r2_r)),
                  FadeOut(VGroup(r3_r_bg, r3_r)), FadeOut(VGroup(conc_r_bg, conc_r)), FadeOut(note2))

        # =====================================================================
        # EXAMPLE 3: 2D Coordinate Plane R^2 (2D Plane)
        # =====================================================================
        note3 = self._note(
            r"\text{Example 3: 2D Coordinate Plane } \mathbb{R}^2 \quad (2\text{D Plane})"
        )
        self.play(FadeIn(note3))
        self.play(FadeIn(self.plane), run_time=1.2)

        r1_r2 = MathTex(r"1.\; \vec{0} \in \mathbb{R}^2 \quad \checkmark \text{ (Origin present)}", color=WHITE).scale(0.75).to_corner(UL).shift(DOWN * 0.7)
        r1_r2_bg = BackgroundRectangle(r1_r2, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r1_r2_bg, r1_r2)))
        self.wait(1.8)

        r2_r2 = MathTex(r"2.\; \vec{u}+\vec{v} \in \mathbb{R}^2 \quad \checkmark \text{ (Testing multiple vector additions in plane:)}", color=GREEN_B).scale(0.75).to_corner(UL).shift(DOWN * 1.3)
        r2_r2_bg = BackgroundRectangle(r2_r2, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r2_r2_bg, r2_r2)))

        sample_pairs_2d = [
            (np.array([2.0, 1.0, 0.0]), np.array([-1.0, 2.0, 0.0])),
            (np.array([-2.0, 1.0, 0.0]), np.array([1.0, -2.0, 0.0])),
            (np.array([-1.5, -1.0, 0.0]), np.array([3.0, 0.5, 0.0])),
        ]

        for u_val, v_val in sample_pairs_2d:
            u_arr = Arrow(ORIGIN, u_val, buff=0, color=VEC_A_COLOR, stroke_width=5)
            v_arr = Arrow(ORIGIN, v_val, buff=0, color=VEC_B_COLOR, stroke_width=5)
            sum_val = u_val + v_val
            sum_arr = Arrow(ORIGIN, sum_val, buff=0, color=RESULT_COLOR, stroke_width=6)

            p1 = DashedLine(u_val, sum_val, color=GRAY_B)
            p2 = DashedLine(v_val, sum_val, color=GRAY_B)

            pair_group = VGroup(u_arr, v_arr, p1, p2, sum_arr)
            self.play(GrowArrow(u_arr), GrowArrow(v_arr), run_time=0.8)
            self.play(Create(p1), Create(p2), GrowArrow(sum_arr), run_time=0.8)
            self.wait(0.6)
            self.play(FadeOut(pair_group), run_time=0.5)

        self.wait(1.8)

        r3_r2 = MathTex(r"3.\; c\vec{v} \in \mathbb{R}^2 \quad \checkmark \text{ (Scalar multiplication sweep in plane:)}", color=BLUE_B).scale(0.75).to_corner(UL).shift(DOWN * 1.9)
        r3_r2_bg = BackgroundRectangle(r3_r2, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(r3_r2_bg, r3_r2)))

        c_2d = ValueTracker(1.0)
        base_2d = np.array([1.5, 1.0, 0.0])
        moving_v_2d = moving_scaled_vector(base_2d, c_2d, VEC_B_COLOR)
        self.add(moving_v_2d)

        self.play(c_2d.animate.set_value(2.0), run_time=1.0)
        self.play(c_2d.animate.set_value(-1.8), run_time=1.2)
        self.play(c_2d.animate.set_value(1.0), run_time=0.8)
        self.wait(1.8)

        self.remove(moving_v_2d)

        conc_r2 = MathTex(r"\therefore \mathbb{R}^2 \text{ IS a valid 2D Vector Space! } \checkmark", color=YELLOW).scale(0.8).to_corner(UR).shift(DOWN * 0.7)
        conc_r2_bg = BackgroundRectangle(conc_r2, color=BLACK, fill_opacity=0.85, buff=0.08)
        self.play(FadeIn(VGroup(conc_r2_bg, conc_r2)))
        self.wait(2.5)

        self._reset()

    # --- 4. Counter Examples (Interactive Question-Pause-Answer Rhythm) -----

    def _vector_space_counterexamples(self):
        title = self._title(r"\text{Vector Space Counter-Examples}")
        self.play(FadeIn(title))

        # --- Counter-Example 1: Offset Line y = x + 2 ---
        set1_box = MathTex(r"\text{Candidate Set 1: } S = \{ (x, y) \mid y = x + 2 \} \quad \text{(Offset Line)}", color=YELLOW).scale(0.85).move_to(UP * 1.0)
        set1_bg = BackgroundRectangle(set1_box, color=BLACK, fill_opacity=0.9, buff=0.15)
        self.play(FadeIn(VGroup(set1_bg, set1_box)))

        q1_box = MathTex(r"\textbf{Is this set a Vector Space?}", color=WHITE).scale(0.95).move_to(DOWN * 0.5)
        q1_bg = BackgroundRectangle(q1_box, color=BLACK, fill_opacity=0.9, buff=0.18)
        self.play(FadeIn(VGroup(q1_bg, q1_box)))

        self.wait(2.0)

        self.play(FadeOut(VGroup(set1_bg, set1_box)), FadeOut(VGroup(q1_bg, q1_box)))
        self._ensure_plane()

        note1 = self._note(
            r"\text{Testing Set 1: Offset Line } y = x + 2 \quad \text{Check Rule 1: } \vec{0} \in S\text{?}"
        )
        self.play(FadeIn(note1))

        offset_line = Line(np.array([-4, -2, 0]), np.array([2, 4, 0]), color=RED_B, stroke_width=4)
        line_label = MathTex(r"y = x + 2", color=RED_B).scale(0.8).next_to(np.array([1, 3, 0]), DR)
        line_label_bg = BackgroundRectangle(line_label, color=BLACK, fill_opacity=0.85, buff=0.08)

        dot_origin = Dot(ORIGIN, color=RED, radius=0.14)
        no_zero_lbl = MathTex(r"\text{Fails Rule 1: } \vec{0} \text{ missing!} \implies \text{NOT a Vector Space } \boldsymbol{\times}", color=RED).scale(0.85).to_corner(UL).shift(DOWN * 0.7)
        no_zero_bg = BackgroundRectangle(no_zero_lbl, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(Create(offset_line), FadeIn(VGroup(line_label_bg, line_label)), FadeIn(dot_origin), FadeIn(VGroup(no_zero_bg, no_zero_lbl)))
        self.wait(2.8)

        self.play(FadeOut(offset_line), FadeOut(VGroup(line_label_bg, line_label)), FadeOut(dot_origin),
                  FadeOut(VGroup(no_zero_bg, no_zero_lbl)), FadeOut(note1))
        self.play(FadeOut(self.plane))

        # --- Counter-Example 2: First Quadrant (x >= 0, y >= 0) ---
        set2_box = MathTex(r"\text{Candidate Set 2: } S = \{ (x, y) \mid x \ge 0, y \ge 0 \} \quad \text{(First Quadrant)}", color=YELLOW).scale(0.85).move_to(UP * 1.0)
        set2_bg = BackgroundRectangle(set2_box, color=BLACK, fill_opacity=0.9, buff=0.15)
        self.play(FadeIn(VGroup(set2_bg, set2_box)))

        q2_box = MathTex(r"\textbf{Is this set a Vector Space?}", color=WHITE).scale(0.95).move_to(DOWN * 0.5)
        q2_bg = BackgroundRectangle(q2_box, color=BLACK, fill_opacity=0.9, buff=0.18)
        self.play(FadeIn(VGroup(q2_bg, q2_box)))

        self.wait(2.0)

        self.play(FadeOut(VGroup(set2_bg, set2_box)), FadeOut(VGroup(q2_bg, q2_box)))
        self._ensure_plane()

        note2 = self._note(
            r"\text{Testing Set 2: First Quadrant } (x \ge 0, y \ge 0) \quad \text{Check Rule 3: } c\vec{v} \in S \text{ for } c < 0"
        )
        self.play(FadeIn(note2))

        quad_poly = Polygon(ORIGIN, np.array([6, 0, 0]), np.array([6, 4, 0]), np.array([0, 4, 0]),
                            color=BLUE_D, fill_opacity=0.25, stroke_width=2)
        quad_label = MathTex(r"\text{First Quadrant: } x \ge 0, y \ge 0", color=BLUE_B).scale(0.8).move_to(np.array([3, 2, 0]))
        quad_label_bg = BackgroundRectangle(quad_label, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(Create(quad_poly), FadeIn(VGroup(quad_label_bg, quad_label)))

        c_quad = ValueTracker(1.0)
        base_quad = np.array([2.0, 1.5, 0.0])
        moving_v_quad = moving_scaled_vector(base_quad, c_quad, VEC_A_COLOR)
        self.add(moving_v_quad)

        neg_label = MathTex(r"\text{Fails Rule 3 for } c = -1: -\vec{u} \notin \text{First Quadrant} \implies \text{NOT a Vector Space } \boldsymbol{\times}", color=RESULT_COLOR).scale(0.8).to_corner(UL).shift(DOWN * 0.7)
        neg_label_bg = BackgroundRectangle(neg_label, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(c_quad.animate.set_value(-1.0), run_time=1.5)
        self.play(FadeIn(VGroup(neg_label_bg, neg_label)))
        self.wait(2.5)

        self.remove(moving_v_quad)
        self._reset()

    # --- 5. Introduce Subspaces S subset V (Grid Hidden) --------------------

    def _subspace_introduction(self):
        title = self._title(r"\text{Subspaces of a Vector Space}")
        self.play(FadeIn(title))

        note = self._note(
            r"\text{A non-empty subset } S \text{ of a Vector Space } V \text{ is a Subspace that is ITSELF a Vector Space}"
        )
        self.play(FadeIn(note))

        axioms = VGroup(
            MathTex(r"\text{A non-empty subset } S \text{ of a Vector Space } V \text{ is a Subspace if it satisfies:}", color=YELLOW),
            MathTex(r"1.\; \vec{0} \in S \quad \text{(Contains the Zero Vector of } V \text{)}", color=WHITE),
            MathTex(r"2.\; \vec{u}, \vec{v} \in S \implies \vec{u} + \vec{v} \in S \quad \text{(Closed under Vector Addition)}", color=GREEN_B),
            MathTex(r"3.\; \vec{v} \in S, c \in \mathbb{R} \implies c\vec{v} \in S \quad \text{(Closed under Scalar Multiplication)}", color=BLUE_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).scale(0.78).shift(UP * 0.1)

        axioms_bg = BackgroundRectangle(axioms, color=BLACK, fill_opacity=0.9, buff=0.2)
        axioms_group = VGroup(axioms_bg, axioms)

        self.play(FadeIn(axioms_group))
        self.wait(3.5)

        self._reset()

    # --- 6. All Possible Subspaces of R^2 (Grid On) -------------------------

    def _subspaces_of_r2(self):
        title = self._title(r"\text{All Possible Subspaces of } \mathbb{R}^2")
        self.play(FadeIn(title))
        self._ensure_plane()

        note = self._note(
            r"\text{Every Subspace of } \mathbb{R}^2 \text{ MUST satisfy all 3 rules and falls into one of 3 types:}"
        )
        self.play(FadeIn(note))

        # 1. Zero Subspace
        dot_origin = Dot(ORIGIN, color=RESULT_COLOR, radius=0.14)
        lbl_zero = MathTex(r"\text{1. Zero Subspace: } \{ \vec{0} \} \quad (0\text{D Origin Point})", color=RESULT_COLOR).scale(0.8).to_corner(UL).shift(DOWN * 0.7)
        lbl_zero_bg = BackgroundRectangle(lbl_zero, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(FadeIn(dot_origin), FadeIn(VGroup(lbl_zero_bg, lbl_zero)))
        self.wait(2.0)

        # 2. Line through origin
        v_coord = np.array([2.0, 1.0, 0.0])
        vec_v, v_label = labeled_vector(v_coord, r"\vec{v}", VEC_B_COLOR, direction=RIGHT, buff=0.15)
        line_v = line_through(ORIGIN, v_coord / np.linalg.norm(v_coord), DIM_RED, stroke_width=4)

        lbl_line = MathTex(r"\text{2. Line through Origin: } L = \{ c\vec{v} \mid c \in \mathbb{R} \} \quad (1\text{D Line})", color=VEC_B_COLOR).scale(0.8).to_corner(UL).shift(DOWN * 1.3)
        lbl_line_bg = BackgroundRectangle(lbl_line, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(GrowArrow(vec_v), Write(v_label), Create(line_v), FadeIn(VGroup(lbl_line_bg, lbl_line)))
        self.wait(2.2)

        # 3. Full plane R^2
        lbl_plane = MathTex(r"\text{3. Entire Plane: } \mathbb{R}^2 \quad (2\text{D Space})", color=GREEN_B).scale(0.8).to_corner(UL).shift(DOWN * 1.9)
        lbl_plane_bg = BackgroundRectangle(lbl_plane, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(FadeIn(VGroup(lbl_plane_bg, lbl_plane)))
        self.wait(3.0)

        self._reset()

    # --- 7. Union of Subspaces (Grid On) ------------------------------------

    def _union_of_subspaces(self):
        title = self._title(r"\text{Union of Subspaces } (U \cup V)")
        self.play(FadeIn(title))
        self._ensure_plane()

        note = self._note(
            r"\text{Union } L_1 \cup L_2 \text{ fails Rule 2 (Addition Closure): } \vec{u} \in L_1, \vec{v} \in L_2 \implies \vec{u}+\vec{v} \notin L_1 \cup L_2"
        )
        self.play(FadeIn(note))

        u_dir = np.array([2.5, 0.0, 0.0])   # Vector on x-axis (L1)
        v_dir = np.array([0.0, 2.0, 0.0])   # Vector on y-axis (L2)

        line1 = line_through(ORIGIN, RIGHT, DIM_BLUE, stroke_width=4)
        line2 = line_through(ORIGIN, UP, DIM_RED, stroke_width=4)

        lbl_l1 = MathTex(r"L_1", color=VEC_A_COLOR).scale(0.8).next_to(np.array([4, 0, 0]), DR)
        lbl_l2 = MathTex(r"L_2", color=VEC_B_COLOR).scale(0.8).next_to(np.array([0, 3, 0]), UL)
        lbl_l1_bg = BackgroundRectangle(lbl_l1, color=BLACK, fill_opacity=0.85, buff=0.08)
        lbl_l2_bg = BackgroundRectangle(lbl_l2, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(Create(line1), Create(line2), FadeIn(VGroup(lbl_l1_bg, lbl_l1)), FadeIn(VGroup(lbl_l2_bg, lbl_l2)))

        vec_u = Arrow(ORIGIN, u_dir, buff=0, color=VEC_A_COLOR)
        vec_v = Arrow(ORIGIN, v_dir, buff=0, color=VEC_B_COLOR)
        label_u = MathTex(r"\vec{u} \in L_1", color=VEC_A_COLOR).scale(0.8).next_to(u_dir, DOWN)
        label_v = MathTex(r"\vec{v} \in L_2", color=VEC_B_COLOR).scale(0.8).next_to(v_dir, LEFT)
        u_bg = BackgroundRectangle(label_u, color=BLACK, fill_opacity=0.85, buff=0.08)
        v_bg = BackgroundRectangle(label_v, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(GrowArrow(vec_u), FadeIn(VGroup(u_bg, label_u)), GrowArrow(vec_v), FadeIn(VGroup(v_bg, label_v)))

        sum_vec = Arrow(ORIGIN, u_dir + v_dir, buff=0, color=RESULT_COLOR)
        sum_label = MathTex(r"\vec{u}+\vec{v} \notin L_1 \cup L_2", color=RESULT_COLOR).scale(0.85).next_to(u_dir + v_dir, UR)
        sum_label_bg = BackgroundRectangle(sum_label, color=BLACK, fill_opacity=0.85, buff=0.08)

        p1 = DashedLine(u_dir, u_dir + v_dir, color=GRAY_B)
        p2 = DashedLine(v_dir, u_dir + v_dir, color=GRAY_B)

        self.play(Create(p1), Create(p2), GrowArrow(sum_vec), FadeIn(VGroup(sum_label_bg, sum_label)))
        self.wait(3.0)

        self._reset()

    # --- 8. Intersection of Subspaces (Grid On) -----------------------------

    def _intersection_of_subspaces(self):
        title = self._title(r"\text{Intersection of Subspaces } (U \cap V)")
        self.play(FadeIn(title))
        self._ensure_plane()

        note = self._note(
            r"\text{Theorem: The Intersection } U \cap V \text{ of any two subspaces } U, V \text{ is ALWAYS a valid Subspace!}"
        )
        self.play(FadeIn(note))

        u_dir = np.array([2.0, 1.0, 0.0])
        v_dir = np.array([-1.0, 2.0, 0.0])

        line_u = line_through(ORIGIN, u_dir / np.linalg.norm(u_dir), DIM_BLUE, stroke_width=4)
        line_v = line_through(ORIGIN, v_dir / np.linalg.norm(v_dir), DIM_RED, stroke_width=4)

        lbl_l1 = MathTex(r"L_1", color=VEC_A_COLOR).scale(0.8).next_to(np.array([4, 2, 0]), DR)
        lbl_l2 = MathTex(r"L_2", color=VEC_B_COLOR).scale(0.8).next_to(np.array([-2, 4, 0]), UL)
        lbl_l1_bg = BackgroundRectangle(lbl_l1, color=BLACK, fill_opacity=0.85, buff=0.08)
        lbl_l2_bg = BackgroundRectangle(lbl_l2, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(Create(line_u), Create(line_v), FadeIn(VGroup(lbl_l1_bg, lbl_l1)), FadeIn(VGroup(lbl_l2_bg, lbl_l2)))

        dot_inter = Dot(ORIGIN, color=RESULT_COLOR, radius=0.14)
        inter_label = MathTex(r"L_1 \cap L_2 = \{ \vec{0} \}", color=RESULT_COLOR).scale(0.85).to_corner(UL).shift(DOWN * 0.7)
        inter_label_bg = BackgroundRectangle(inter_label, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(FadeIn(dot_inter), FadeIn(VGroup(inter_label_bg, inter_label)))
        self.wait(3.5)

        self._reset()

    # --- 9. Summary (Grid Hidden) -------------------------------------------

    def _summary(self):
        title = self._title(r"\text{Summary: Vector Spaces \& Subspaces}")
        self.play(FadeIn(title))

        note = self._note(
            r"\text{Zero Vector Inclusion } \cdot \text{ Vector Addition Closure } \cdot \text{ Scalar Multiplication Closure}"
        )
        self.play(FadeIn(note))

        summary_box = VGroup(
            MathTex(r"\bullet \; \text{Real Spaces } \mathbb{R}^n: \text{Line } \mathbb{R}\text{, Plane } \mathbb{R}^2\text{, 3D Space } \mathbb{R}^3\text{, } n\text{-tuples}", color=WHITE),
            MathTex(r"\bullet \; \text{Vector Space } V: \text{Contains } \vec{0}\text{, closed under } \vec{u}+\vec{v} \in V \text{ and } c\vec{v} \in V", color=YELLOW),
            MathTex(r"\bullet \; \text{Subspace } S \subseteq V: \text{A non-empty subset of a Vector Space } V \text{ inheriting the 3 rules}", color=GREEN_B),
            MathTex(r"\bullet \; \text{Subspaces of } \mathbb{R}^2: \text{Origin } \{ \vec{0} \}\text{, lines through origin } L\text{, and full plane } \mathbb{R}^2", color=BLUE_B),
            MathTex(r"\bullet \; \text{Operations: } U \cap V \text{ IS a valid subspace; Union } U \cup V \text{ fails addition closure}", color=VEC_C_COLOR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).scale(0.62).shift(UP * 0.25)

        if summary_box.width > 11.5:
            summary_box.scale_to_fit_width(11.5)

        bg = BackgroundRectangle(summary_box, color=BLACK, fill_opacity=0.9, buff=0.2)
        group = VGroup(bg, summary_box)

        self.play(FadeIn(group), run_time=1.5)
        self.wait(3.5)

        self._reset()
