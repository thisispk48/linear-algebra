"""
Shared utilities for linear algebra visualizations built on top of Manim.
"""
from manim import *

# Constant color definitions for linear algebra visualizations
VEC_A_COLOR = BLUE
VEC_B_COLOR = RED
SPAN_COLOR = YELLOW_A
GRID_COLOR = GRAY_D
BASIS_I_COLOR = GREEN
BASIS_J_COLOR = GOLD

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
