"""
Manim scene for Section 1.1.3: A Tiny Classroom Example
Visualizes student test scores in 3D and discovers the hidden "g factor"
"""

from manim import *
import numpy as np

class StudentScores3D(ThreeDScene):
    """
    Animates the discovery of a latent factor (g) from student test scores.
    Shows transformation from table -> 3D scatter -> diagonal compression -> 1D factor
    """

    def construct(self):
        # Student data: [Vocabulary, Arithmetic, Memory]
        students = {
            'A': [92, 88, 90],
            'B': [85, 80, 82],
            'C': [60, 65, 63],
            'D': [55, 58, 56],
            'E': [70, 72, 68]
        }

        # Part 1: Show the data table
        self.show_data_table(students)
        self.wait(2)

        # Part 2: Transform to 3D scatter plot
        self.transform_to_3d(students)
        self.wait(2)

        # Part 3: Reveal the diagonal pattern
        self.reveal_diagonal()
        self.wait(2)

        # Part 4: Compress to 1D (the g factor)
        self.compress_to_1d()
        self.wait(2)

    def show_data_table(self, students):
        """Display the student scores as a table"""
        # Title
        title = Text("Student Test Scores", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # Create table data
        table_data = [["Student", "Vocabulary", "Arithmetic", "Memory"]]
        for name, scores in students.items():
            table_data.append([name] + [str(s) for s in scores])

        # Create table
        table = Table(
            table_data,
            include_outer_lines=True,
            line_config={"stroke_width": 1, "color": BLUE_D}
        ).scale(0.5)

        # Color-code rows by performance level
        # Students A, B = high (green), C, D = low (red), E = medium (yellow)
        colors = {
            'A': GREEN_C, 'B': GREEN_C,
            'C': RED_C, 'D': RED_C,
            'E': YELLOW_C
        }

        self.play(Create(table))
        self.wait(1)

        # Highlight pattern: all three scores tend to move together
        for i, (name, _) in enumerate(students.items(), start=1):
            row_cells = table.get_rows()[i]
            self.play(
                *[cell.animate.set_color(colors[name]) for cell in row_cells],
                run_time=0.4
            )

        self.wait(1)

        # Add observation text
        observation = Text(
            "Notice: scores move together",
            font_size=30,
            color=YELLOW
        ).next_to(table, DOWN, buff=0.5)
        self.play(FadeIn(observation))

        self.table = table
        self.title = title
        self.observation = observation

    def transform_to_3d(self, students):
        """Transform table into 3D scatter plot"""
        # Fade out table and observation
        self.play(
            FadeOut(self.table),
            FadeOut(self.observation),
            self.title.animate.scale(0.7).to_corner(UL)
        )

        # Set up 3D axes
        axes = ThreeDAxes(
            x_range=[0, 100, 20],
            y_range=[0, 100, 20],
            z_range=[0, 100, 20],
            x_length=6,
            y_length=6,
            z_length=6,
            axis_config={"include_tip": True, "include_numbers": False}
        )

        # Axis labels
        x_label = Text("Vocabulary", font_size=24).next_to(axes.x_axis, RIGHT)
        y_label = Text("Arithmetic", font_size=24).next_to(axes.y_axis, UP)
        z_label = Text("Memory", font_size=24).next_to(axes.z_axis, OUT)

        # Create 3D points
        colors = {
            'A': GREEN, 'B': GREEN,
            'C': RED, 'D': RED,
            'E': YELLOW
        }

        dots = VGroup()
        labels = VGroup()

        for name, scores in students.items():
            # Scale scores to fit axes (divide by 100 to normalize, then scale by axis length)
            point_coords = axes.c2p(scores[0], scores[1], scores[2])

            dot = Dot3D(point=point_coords, radius=0.1, color=colors[name])
            label = Text(name, font_size=20, color=colors[name])
            label.next_to(dot, OUT + RIGHT, buff=0.1)

            dots.add(dot)
            labels.add(label)

        # Animate creation of 3D plot
        self.play(Create(axes), run_time=2)
        self.play(
            Write(x_label),
            Write(y_label),
            Write(z_label),
            run_time=1.5
        )

        # Move camera to 3D view
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES)
        self.begin_ambient_camera_rotation(rate=0.1)

        # Create dots one by one
        for dot, label in zip(dots, labels):
            self.play(
                GrowFromCenter(dot),
                FadeIn(label),
                run_time=0.5
            )

        self.wait(2)
        self.stop_ambient_camera_rotation()

        self.axes = axes
        self.dots = dots
        self.labels = labels
        self.axis_labels = VGroup(x_label, y_label, z_label)

    def reveal_diagonal(self):
        """Rotate view to reveal diagonal pattern and draw best-fit line"""
        # Add text
        diagonal_text = Text(
            "Points lie near a diagonal!",
            font_size=30,
            color=YELLOW
        ).to_edge(DOWN)

        self.add_fixed_in_frame_mobjects(diagonal_text)
        self.play(Write(diagonal_text))

        # Rotate camera to show diagonal clearly
        self.play(
            self.camera.frame.animate.set_euler_angles(
                phi=65 * DEGREES,
                theta=225 * DEGREES
            ),
            run_time=3
        )
        self.wait(1)

        # Draw the diagonal line (best fit through the points)
        # Direction: points from low scores to high scores
        # Approximate direction vector (all three dimensions increase together)
        start_point = self.axes.c2p(50, 50, 50)
        end_point = self.axes.c2p(95, 95, 95)

        diagonal_line = Line3D(
            start=self.axes.c2p(45, 45, 45),
            end=self.axes.c2p(95, 95, 95),
            color=GOLD,
            stroke_width=4
        )

        self.play(Create(diagonal_line), run_time=2)
        self.wait(1)

        # Label the line
        g_label = Text("g factor", font_size=28, color=GOLD)
        g_label.rotate(PI/2, axis=RIGHT)
        g_label.next_to(diagonal_line, OUT + UP)

        self.play(FadeIn(g_label))

        self.diagonal_line = diagonal_line
        self.diagonal_text = diagonal_text
        self.g_label = g_label

    def compress_to_1d(self):
        """Show compression from 3D to 1D along the diagonal"""
        # Add text
        compression_text = Text(
            "Compression: 3D → 1D",
            font_size=30,
            color=BLUE
        ).to_edge(DOWN, buff=1.5)

        self.add_fixed_in_frame_mobjects(compression_text)
        self.play(
            FadeOut(self.diagonal_text),
            FadeIn(compression_text)
        )

        # Rotate to look along the diagonal
        self.play(
            self.camera.frame.animate.set_euler_angles(
                phi=90 * DEGREES,
                theta=225 * DEGREES
            ),
            run_time=3
        )

        # Project dots onto the diagonal
        # For visualization, show projection lines
        projections = VGroup()

        for dot in self.dots:
            # Project each point onto the diagonal line
            # (simplified - perpendicular to diagonal)
            dot_pos = dot.get_center()

            # Find closest point on line (simplified calculation)
            # Line direction: (1, 1, 1) normalized
            line_dir = np.array([1, 1, 1]) / np.sqrt(3)
            line_start = self.axes.c2p(45, 45, 45)

            # Project
            v = dot_pos - line_start
            projection_length = np.dot(v, line_dir)
            projected_point = line_start + projection_length * line_dir

            projection_line = DashedLine3D(
                start=dot_pos,
                end=projected_point,
                color=GRAY,
                stroke_width=2
            )
            projections.add(projection_line)

        self.play(Create(projections), run_time=2)
        self.wait(1)

        # Show 1D representation on the side
        number_line = NumberLine(
            x_range=[0, 100, 20],
            length=6,
            include_numbers=True,
            label_direction=DOWN
        )
        number_line.to_edge(RIGHT)

        g_axis_label = Text("g factor →", font_size=24).next_to(number_line, UP)

        self.add_fixed_in_frame_mobjects(number_line, g_axis_label)
        self.play(
            Create(number_line),
            Write(g_axis_label)
        )

        # Map students to g factor values (average of their scores)
        students_1d = {
            'A': 90, 'B': 82.3, 'C': 62.7,
            'D': 56.3, 'E': 70
        }

        colors = {
            'A': GREEN, 'B': GREEN,
            'C': RED, 'D': RED,
            'E': YELLOW
        }

        for name, g_value in students_1d.items():
            dot_1d = Dot(
                number_line.n2p(g_value),
                color=colors[name],
                radius=0.08
            )
            label_1d = Text(name, font_size=18, color=colors[name])
            label_1d.next_to(dot_1d, DOWN, buff=0.2)

            self.add_fixed_in_frame_mobjects(dot_1d, label_1d)
            self.play(
                GrowFromCenter(dot_1d),
                FadeIn(label_1d),
                run_time=0.4
            )

        self.wait(2)

        # Final message
        final_text = Text(
            "3 numbers → 1 latent factor",
            font_size=32,
            color=GOLD
        ).to_edge(DOWN)

        self.add_fixed_in_frame_mobjects(final_text)
        self.play(
            FadeOut(compression_text),
            FadeIn(final_text)
        )

        self.wait(3)


class SimpleTableToPoints(Scene):
    """
    Simpler 2D version - shows table transforming to 2D scatter plot
    Easier to render and understand
    """

    def construct(self):
        # Student data: [Vocabulary, Arithmetic]
        students = {
            'A': [92, 88],
            'B': [85, 80],
            'C': [60, 65],
            'D': [55, 58],
            'E': [70, 72]
        }

        # Part 1: Show table
        title = Text("Student Scores: Hidden Pattern?", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))

        table_data = [["Student", "Vocabulary", "Arithmetic"]]
        for name, scores in students.items():
            table_data.append([name] + [str(s) for s in scores])

        table = Table(
            table_data,
            include_outer_lines=True,
        ).scale(0.6)

        self.play(Create(table))
        self.wait(2)

        # Part 2: Transform to scatter plot
        self.play(FadeOut(table))

        # Create axes
        axes = Axes(
            x_range=[0, 100, 20],
            y_range=[0, 100, 20],
            x_length=7,
            y_length=7,
            axis_config={"include_tip": True}
        )

        x_label = Text("Vocabulary", font_size=24).next_to(axes.x_axis, DOWN)
        y_label = Text("Arithmetic", font_size=24).next_to(axes.y_axis, LEFT)

        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label)
        )

        # Plot points
        colors = {
            'A': GREEN, 'B': GREEN,
            'C': RED, 'D': RED,
            'E': YELLOW
        }

        dots = VGroup()
        labels = VGroup()

        for name, scores in students.items():
            point = axes.c2p(scores[0], scores[1])
            dot = Dot(point, color=colors[name], radius=0.12)
            label = Text(name, font_size=20, color=colors[name])
            label.next_to(dot, UR, buff=0.1)

            dots.add(dot)
            labels.add(label)

        self.play(
            *[GrowFromCenter(d) for d in dots],
            *[FadeIn(l) for l in labels],
            run_time=2
        )

        self.wait(1)

        # Draw diagonal line
        diagonal = Line(
            axes.c2p(45, 45),
            axes.c2p(95, 95),
            color=GOLD,
            stroke_width=4
        )

        diagonal_label = Text("Hidden factor", font_size=28, color=GOLD)
        diagonal_label.next_to(diagonal, UR)

        self.play(Create(diagonal), Write(diagonal_label))
        self.wait(2)

        # Add insight
        insight = Text(
            "One dimension explains most variation",
            font_size=30,
            color=YELLOW
        ).to_edge(DOWN)

        self.play(FadeIn(insight))
        self.wait(3)
