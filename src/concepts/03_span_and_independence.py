"""
03 — Span and Linear Independence: formalizing reachable space and geometric redundancy.

This file contains ONE Scene (`SpanAndIndependence`) that flows through the concept
in 6 sections, producing one combined video.

Render:
    ./render.sh src/concepts/03_span_and_independence.py SpanAndIndependence
"""
import numpy as np
from manim import *

from src.manim.utils import (
    VEC_A_COLOR,
    VEC_B_COLOR,
    VEC_C_COLOR,
    RESULT_COLOR,
    create_plane,
    combination_parts,
    coeff_readout,
    labeled_vector,
    line_through,
)

DIM_RED = RED_E     # line swept out by red vector
DIM_BLUE = BLUE_E   # line swept out by blue vector


class SpanAndIndependence(Scene):
    """One continuous walkthrough of Span, Linear Dependence, and Linear Independence."""

    def construct(self):
        self.plane = create_plane()
        self.play(Create(self.plane), run_time=1.2)

        self._span_definition()
        self._span_in_2d()
        self._linear_dependence()
        self._ways_to_reach_zero()
        self._system_of_equations()
        self._summary()
        self.wait(1)

    # --- helpers shared by sections ----------------------------------------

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

    def _ensure_plane(self):
        """Ensure grid plane is visible for geometric sections."""
        if self.plane not in self.mobjects:
            self.play(FadeIn(self.plane), run_time=1.0)

    # --- 1. formal definition of span ---------------------------------------

    def _span_definition(self):
        title = self._title("The Span of Vectors")
        if self.plane in self.mobjects:
            self.play(FadeOut(self.plane), FadeIn(title))
        else:
            self.play(FadeIn(title))

        note = self._note(
            r"\text{The Span of a set of vectors is the set of all possible linear combinations}"
        )
        self.play(FadeIn(note))

        # Centered formula box with clear presentation
        formula = MathTex(
            r"\text{Span}(\vec{v}_1, \vec{v}_2, \dots, \vec{v}_k) = \left\{ c_1\vec{v}_1 + c_2\vec{v}_2 + \dots + c_k\vec{v}_k \;\middle|\; c_i \in \mathbb{R} \right\}",
            color=YELLOW
        ).scale(0.85).move_to(ORIGIN)
        formula_bg = BackgroundRectangle(formula, color=BLACK, fill_opacity=0.9, buff=0.2)
        formula_group = VGroup(formula_bg, formula)

        self.play(FadeIn(formula_group))
        self.wait(2.5)

        self._reset()

    # --- 2. span of 0, 1, 2, and 3 vectors in 2D ----------------------------

    def _span_in_2d(self):
        title = self._title("Span of Vector Sets in 2D")
        self.play(FadeIn(title))
        self._ensure_plane()

        # (a) Singleton set with Zero Vector -> Origin
        note1 = self._note(r"\text{Set containing only the Zero Vector } \{ \vec{0} \} \longrightarrow \text{Origin (a single point)}")
        dot_origin = Dot(ORIGIN, color=RESULT_COLOR, radius=0.1)
        label_0d_raw = MathTex(r"\text{Span}(\vec{0}) = \{ \vec{0} \}", color=RESULT_COLOR).scale(0.8).next_to(dot_origin, UR)
        label_0d_bg = BackgroundRectangle(label_0d_raw, color=BLACK, fill_opacity=0.85, buff=0.08)
        label_0d = VGroup(label_0d_bg, label_0d_raw)

        self.play(FadeIn(note1), FadeIn(dot_origin), Write(label_0d))
        self.wait(1.5)
        self.play(FadeOut(dot_origin), FadeOut(label_0d), FadeOut(note1))

        # (b) 1 non-zero vector -> Line
        note2 = self._note(r"\text{1 non-zero vector } \vec{v} \longrightarrow \text{Line through the Origin}")
        v_coord = np.array([2.0, 1.0, 0.0])
        vec_v, v_label = labeled_vector(v_coord, r"\vec{v}", VEC_B_COLOR, direction=RIGHT)
        line_v = line_through(ORIGIN, v_coord / np.linalg.norm(v_coord), DIM_RED, stroke_width=4)
        label_1d = MathTex(r"\text{Span}(\vec{v}) \text{ is a line}", color=VEC_B_COLOR).scale(0.8).to_corner(UL).shift(DOWN * 0.8)
        label_1d_bg = BackgroundRectangle(label_1d, color=BLACK, fill_opacity=0.85, buff=0.08)

        self.play(FadeIn(note2), GrowArrow(vec_v), Write(v_label))
        self.play(Create(line_v), FadeIn(VGroup(label_1d_bg, label_1d)))
        self.wait(1.5)
        self.play(FadeOut(vec_v), FadeOut(v_label), FadeOut(line_v), FadeOut(VGroup(label_1d_bg, label_1d)), FadeOut(note2))

        # (c) 2 non-collinear vectors -> 2D Plane
        note3 = self._note(r"\text{2 non-collinear vectors } \vec{u}, \vec{v} \longrightarrow \text{Entire 2D plane}")
        u_coord = np.array([2.0, 1.0, 0.0])
        v_coord = np.array([-1.0, 1.0, 0.0])
        vec_u, u_label = labeled_vector(u_coord, r"\vec{u}", VEC_A_COLOR, direction=UR)
        vec_v, v_label = labeled_vector(v_coord, r"\vec{v}", VEC_B_COLOR, direction=UL)
        label_2d = MathTex(r"\text{Span}(\vec{u}, \vec{v}) \text{ is the full 2D plane}", color=RESULT_COLOR).scale(0.8).to_corner(UL).shift(DOWN * 0.8)
        label_2d_bg = BackgroundRectangle(label_2d, color=BLACK, fill_opacity=0.85, buff=0.08)
        label_2d_group = VGroup(label_2d_bg, label_2d)

        self.play(FadeIn(note3), GrowArrow(vec_u), GrowArrow(vec_v), Write(u_label), Write(v_label))

        grid_lines = VGroup()
        for k in range(-3, 4):
            grid_lines.add(line_through(k * u_coord, v_coord / np.linalg.norm(v_coord), DIM_RED, stroke_width=2))
            grid_lines.add(line_through(k * v_coord, u_coord / np.linalg.norm(u_coord), DIM_BLUE, stroke_width=2))
        self.play(Create(grid_lines), FadeIn(label_2d_group), run_time=1.2)
        self.wait(1.5)

        # (d) Question Pause before 3 vectors in 2D
        # Cleanly fade out label_2d_group before adding question box
        self.play(FadeOut(label_2d_group))

        question_text = MathTex(r"\text{Question: What happens if we add a 3rd vector } \vec{w} \text{ in 2D?}", color=YELLOW).scale(0.8).to_corner(UL).shift(DOWN * 0.8)
        question_bg = BackgroundRectangle(question_text, color=BLACK, fill_opacity=0.85, buff=0.1)
        question_group = VGroup(question_bg, question_text)

        self.play(FadeIn(question_group))
        
        # Position w_label to direction=RIGHT so it sits safely below y=2.0 and avoids top text zone
        w_coord = np.array([1.0, 2.0, 0.0])
        vec_w, w_label = labeled_vector(w_coord, r"\vec{w}", VEC_C_COLOR, direction=RIGHT, buff=0.15)
        self.play(GrowArrow(vec_w), Write(w_label))

        # Pause 3 seconds for audience reflection
        self.wait(3.0)

        # Reveal answer
        answer_text = MathTex(r"\text{Answer: } \text{Span}(\vec{u}, \vec{v}, \vec{w}) \text{ is still the same 2D plane!}", color=RESULT_COLOR).scale(0.8).to_corner(UL).shift(DOWN * 0.8)
        answer_bg = BackgroundRectangle(answer_text, color=BLACK, fill_opacity=0.85, buff=0.1)
        answer_group = VGroup(answer_bg, answer_text)

        self.play(Transform(question_group, answer_group))
        self.wait(2.0)

        self._reset()

    # --- 3. linear dependence intuition -----------------------------------

    def _linear_dependence(self):
        title = self._title("Linear Dependence (Intuition)")
        self.play(FadeIn(title))

        # Example 1: Non-collinear vectors
        note1 = self._note(
            r"\text{Case 1: } \vec{v} \text{ points in a NEW direction that } \vec{u} \text{ cannot reach on its own}",
            r"\vec{v} \notin \text{Span}(\vec{u}) \implies \text{Span}(\vec{u}, \vec{v}) \text{ grows from a line to the plane}"
        )
        u1 = np.array([2.0, 1.0, 0.0])
        v1 = np.array([-1.0, 1.0, 0.0])
        vec_u1, u1_label = labeled_vector(u1, r"\vec{u}", VEC_A_COLOR, direction=DR)
        vec_v1, v1_label = labeled_vector(v1, r"\vec{v}", VEC_B_COLOR, direction=UL)
        line_u1 = line_through(ORIGIN, u1 / np.linalg.norm(u1), DIM_BLUE, stroke_width=3)

        self.play(FadeIn(note1), GrowArrow(vec_u1), Create(line_u1), Write(u1_label))
        self.play(GrowArrow(vec_v1), Write(v1_label))
        self.wait(2.0)
        self.play(FadeOut(vec_u1), FadeOut(vec_v1), FadeOut(u1_label), FadeOut(v1_label), FadeOut(line_u1), FadeOut(note1))

        # Example 2: Collinear vectors
        note2 = self._note(
            r"\text{Case 2: } \vec{v} = -2\vec{u} \text{ lies on the SAME line as } \vec{u}",
            r"\vec{v} \in \text{Span}(\vec{u}) \implies \vec{v} \text{ adds NO new direction (it is redundant!)}"
        )
        u2 = np.array([2.0, 1.0, 0.0])
        v2 = np.array([-4.0, -2.0, 0.0])
        vec_u2, u2_label = labeled_vector(u2, r"\vec{u}", VEC_A_COLOR, direction=UR)
        vec_v2, v2_label = labeled_vector(v2, r"\vec{v}", VEC_B_COLOR, direction=DL)
        line_u2 = line_through(ORIGIN, u2 / np.linalg.norm(u2), DIM_BLUE, stroke_width=3)

        self.play(FadeIn(note2), GrowArrow(vec_u2), Create(line_u2), Write(u2_label))
        self.play(GrowArrow(vec_v2), Write(v2_label))
        self.wait(2.0)
        self.play(FadeOut(vec_u2), FadeOut(vec_v2), FadeOut(u2_label), FadeOut(v2_label), FadeOut(line_u2), FadeOut(note2))

        # Example 3: 3 vectors in 2D
        note3 = self._note(
            r"\text{Case 3: } \vec{w} = \vec{u} + \vec{v} \text{ already lies in } \text{Span}(\vec{u}, \vec{v})",
            r"\vec{w} \text{ can be written as a linear combination of } \vec{u} \text{ and } \vec{v} \implies \text{redundant}"
        )
        u3 = np.array([2.0, 0.0, 0.0])
        v3 = np.array([0.0, 2.0, 0.0])
        w3 = np.array([2.0, 2.0, 0.0])
        vec_u3, u3_label = labeled_vector(u3, r"\vec{u}", VEC_A_COLOR, direction=DOWN)
        vec_v3, v3_label = labeled_vector(v3, r"\vec{v}", VEC_B_COLOR, direction=LEFT)
        vec_w3, w3_label = labeled_vector(w3, r"\vec{w}", VEC_C_COLOR, direction=UR)

        self.play(FadeIn(note3), GrowArrow(vec_u3), GrowArrow(vec_v3), GrowArrow(vec_w3),
                  Write(u3_label), Write(v3_label), Write(w3_label))
        self.wait(2.0)

        # Conclusion Note
        note_conclusion = self._note(
            r"\text{A set of vectors is } \mathbf{Linearly\; Dependent} \text{ if at least one vector is redundant}",
            r"\text{(i.e. at least one vector lies in the span of the others)}"
        )
        self.play(FadeOut(note3), FadeIn(note_conclusion))
        self.wait(2.5)

        self._reset()

    # --- 4. ways to reach zero vector -------------------------------------

    def _ways_to_reach_zero(self):
        title = self._title("Ways to Reach the Zero Vector")
        self.play(FadeIn(title))

        prompt = self._note(
            r"\text{Question: What are the ways to reach the zero vector } \vec{0} \text{ using linear combinations?}"
        )
        self.play(FadeIn(prompt))
        self.wait(1.5)
        self.play(FadeOut(prompt))

        # Part 1: Linearly Independent Case
        note_indep = self._note(
            r"\text{Linearly Independent: } \vec{u} = \begin{bmatrix} 2 \\ 0 \end{bmatrix}, \vec{v} = \begin{bmatrix} 0 \\ 2 \end{bmatrix}",
            r"\text{To reach } c_1\vec{u} + c_2\vec{v} = \vec{0} \implies \text{the ONLY way is } c_1 = 0 \text{ and } c_2 = 0"
        )
        u = np.array([2.0, 0.0, 0.0])
        v = np.array([0.0, 2.0, 0.0])

        c1 = ValueTracker(1.0)
        c2 = ValueTracker(1.0)
        au, bv, point = combination_parts(u, v, c1, c2)
        readout, numbers = coeff_readout(
            r"c_1\vec{u}+c_2\vec{v}", RESULT_COLOR,
            [(r"c_1", c1, VEC_A_COLOR), (r"c_2", c2, VEC_B_COLOR)],
        )

        self.play(FadeIn(note_indep), FadeIn(au), FadeIn(bv), FadeIn(point), FadeIn(readout))
        self.wait(0.5)
        self.play(c1.animate.set_value(0.0), c2.animate.set_value(0.0), run_time=1.8)
        self.wait(1.8)

        for m in (au, bv, point, *numbers):
            m.clear_updaters()
        self.play(FadeOut(au), FadeOut(bv), FadeOut(point), FadeOut(readout), FadeOut(note_indep))

        # Part 2: Linearly Dependent Case
        note_dep = self._note(
            r"\text{Linearly Dependent: } \vec{u} = \begin{bmatrix} 2 \\ 0 \end{bmatrix}, \vec{v} = \begin{bmatrix} 0 \\ 2 \end{bmatrix}, \vec{w} = \begin{bmatrix} 2 \\ 2 \end{bmatrix}",
            r"\text{There is MORE THAN ONE WAY to reach } \vec{0} \text{ (e.g. } 1\vec{u} + 1\vec{v} - 1\vec{w} = \vec{0} \text{)}"
        )
        self.play(FadeIn(note_dep))

        w = np.array([2.0, 2.0, 0.0])
        arrow_u = Vector(u, color=VEC_A_COLOR)
        label_u_raw = MathTex(r"1\vec{u}", color=VEC_A_COLOR).scale(0.8).next_to(arrow_u.get_center(), DOWN)
        label_u = VGroup(BackgroundRectangle(label_u_raw, color=BLACK, fill_opacity=0.85, buff=0.08), label_u_raw)

        arrow_v = Arrow(u, u + v, buff=0, color=VEC_B_COLOR)
        label_v_raw = MathTex(r"1\vec{v}", color=VEC_B_COLOR).scale(0.8).next_to(arrow_v.get_center(), RIGHT)
        label_v = VGroup(BackgroundRectangle(label_v_raw, color=BLACK, fill_opacity=0.85, buff=0.08), label_v_raw)

        arrow_neg_w = Arrow(u + v, ORIGIN, buff=0, color=VEC_C_COLOR)
        label_neg_w_raw = MathTex(r"-1\vec{w}", color=VEC_C_COLOR).scale(0.8).next_to(arrow_neg_w.get_center(), UL)
        label_neg_w = VGroup(BackgroundRectangle(label_neg_w_raw, color=BLACK, fill_opacity=0.85, buff=0.08), label_neg_w_raw)

        self.play(GrowArrow(arrow_u), Write(label_u))
        self.play(GrowArrow(arrow_v), Write(label_v))
        self.play(GrowArrow(arrow_neg_w), Write(label_neg_w))

        origin_dot = Dot(ORIGIN, color=RESULT_COLOR, radius=0.12)
        zero_label_raw = MathTex(r"= \vec{0}", color=RESULT_COLOR).scale(0.9).next_to(origin_dot, DL)
        zero_label = VGroup(BackgroundRectangle(zero_label_raw, color=BLACK, fill_opacity=0.85, buff=0.08), zero_label_raw)
        self.play(FadeIn(origin_dot), Write(zero_label))
        self.wait(2.2)

        self._reset()

    # --- 5. system of linear equations & solutions -------------------------

    def _system_of_equations(self):
        title = self._title("Algebraic Meaning & System of Equations")
        self.play(FadeIn(title))

        note = self._note(
            r"\text{Translating } c_1\vec{u} + c_2\vec{v} + c_3\vec{w} = \vec{0} \text{ into a system of linear equations}"
        )
        self.play(FadeIn(note))

        # Vector equation
        eq1 = MathTex(
            r"c_1 \begin{bmatrix} 2 \\ 0 \end{bmatrix} + c_2 \begin{bmatrix} 0 \\ 2 \end{bmatrix} + c_3 \begin{bmatrix} 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}",
            color=YELLOW
        ).scale(0.85).shift(UP * 1.5)
        eq1_bg = BackgroundRectangle(eq1, color=BLACK, fill_opacity=0.85, buff=0.12)

        self.play(FadeIn(VGroup(eq1_bg, eq1)))
        self.wait(1.0)

        # System of linear equations
        sys_eq = MathTex(
            r"\begin{cases} 2 c_1 + 0 c_2 + 2 c_3 = 0 \\ 0 c_1 + 2 c_2 + 2 c_3 = 0 \end{cases}",
            color=RESULT_COLOR
        ).scale(0.95).shift(DOWN * 0.2)
        sys_bg = BackgroundRectangle(sys_eq, color=BLACK, fill_opacity=0.85, buff=0.15)

        self.play(FadeIn(VGroup(sys_bg, sys_eq)))
        self.wait(1.5)

        # Connect to "Solutions"
        sol_note = self._note(
            r"\text{Linearly Independent } \implies \text{Only the TRIVIAL solution } c_1=c_2=c_3=0",
            r"\text{Linearly Dependent } \implies \text{NON-TRIVIAL solutions exist (e.g. } c_1=1, c_2=1, c_3=-1 \text{)}"
        )
        self.play(FadeOut(note), FadeIn(sol_note))
        self.wait(3.0)

        self._reset()

    # --- 6. summary / recap ------------------------------------------------

    def _summary(self):
        title = self._title("Summary: Span & Independence")
        if self.plane in self.mobjects:
            self.play(FadeOut(self.plane), FadeIn(title))
        else:
            self.play(FadeIn(title))

        note = self._note(
            r"\text{Independent vectors add new directions } \cdot \text{ Dependent vectors are geometrically redundant}"
        )
        self.play(FadeIn(note))

        summary_box = VGroup(
            MathTex(r"\bullet \text{ Span: } \text{Set of all linear combinations } c_1\vec{v}_1 + \dots + c_k\vec{v}_k", color=WHITE),
            MathTex(r"\bullet \text{ Dependent: } \text{At least one vector is redundant } (\text{lies in span of others})", color=RED_B),
            MathTex(r"\quad \implies \text{More than one way to reach } \vec{0} \text{ (non-trivial solutions exist)}", color=RED_B),
            MathTex(r"\bullet \text{ Independent: } \text{No vector is redundant } (\text{each adds a new direction})", color=GREEN_B),
            MathTex(r"\quad \implies \text{The ONLY way to reach } \vec{0} \text{ is scaling all vectors by 0 } (c_i = 0)", color=GREEN_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).scale(0.75).shift(UP * 0.3)

        bg = BackgroundRectangle(summary_box, color=BLACK, fill_opacity=0.85, buff=0.25)
        group = VGroup(bg, summary_box)

        self.play(FadeIn(group), run_time=1.5)
        self.wait(3.0)

        self._reset()
