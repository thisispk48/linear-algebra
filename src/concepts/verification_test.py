from manim import *
from src.manim.utils import BASIS_I_COLOR, BASIS_J_COLOR, VEC_A_COLOR, create_labeled_vector

class VerificationTest(Scene):
    def construct(self):
        # Create a coordinate grid
        grid = NumberPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            background_line_style={
                "stroke_color": GRAY,
                "stroke_width": 2,
                "stroke_opacity": 0.5
            }
        )
        self.play(Create(grid), run_time=1.5)

        # Draw a custom vector utilizing our local package utilities
        vec = create_labeled_vector(
            vector_coord=[3, 2, 0],
            label_text=r"\vec{v} = 3\hat{i} + 2\hat{j}",
            color=VEC_A_COLOR
        )
        
        self.play(GrowArrow(vec[0]))
        self.play(Write(vec[1]))
        self.wait(2)
