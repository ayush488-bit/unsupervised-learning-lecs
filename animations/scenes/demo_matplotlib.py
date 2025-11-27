"""
Matplotlib demo for Section 1.1.3: Student Test Scores
Creates static visualizations that show the key insights
Can be run without Manim installation
"""

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.patches import FancyBboxPatch
import matplotlib.patches as mpatches

# Student data
students = {
    'A': [92, 88, 90],
    'B': [85, 80, 82],
    'C': [60, 65, 63],
    'D': [55, 58, 56],
    'E': [70, 72, 68]
}

# Color scheme (3Blue1Brown inspired)
colors = {
    'A': '#83C167', 'B': '#83C167',  # Green (high performers)
    'C': '#FC6255', 'D': '#FC6255',  # Red (low performers)
    'E': '#FFC300'                    # Yellow (medium)
}

# Background and text colors (dark theme like 3B1B)
BG_COLOR = '#0F0F0F'
TEXT_COLOR = '#FFFFFF'
GRID_COLOR = '#2F2F2F'
GOLD = '#FFD700'


def create_complete_figure():
    """Create a comprehensive figure showing all stages of the analysis"""

    fig = plt.figure(figsize=(20, 12), facecolor=BG_COLOR)
    fig.suptitle('Discovering the Hidden "g Factor" in Student Scores',
                 fontsize=24, color=TEXT_COLOR, y=0.98, fontweight='bold')

    # ============ PANEL 1: Data Table ============
    ax1 = fig.add_subplot(2, 3, 1)
    ax1.axis('off')
    ax1.set_title('1. The Data (No Labels)', fontsize=16, color=TEXT_COLOR, pad=20)

    # Create table
    table_data = [['Student', 'Vocab', 'Arith', 'Memory']]
    for name, scores in students.items():
        table_data.append([name] + scores)

    table = ax1.table(cellText=table_data, cellLoc='center', loc='center',
                      bbox=[0.1, 0.2, 0.8, 0.7])

    # Style table
    table.auto_set_font_size(False)
    table.set_fontsize(11)

    for i in range(len(table_data)):
        for j in range(4):
            cell = table[(i, j)]
            cell.set_facecolor(BG_COLOR)
            cell.set_edgecolor(GRID_COLOR)
            cell.set_text_props(color=TEXT_COLOR)

            # Color-code student rows
            if i > 0:
                student_name = table_data[i][0]
                cell.set_facecolor(colors[student_name] + '33')  # Add transparency

    # Header row
    for j in range(4):
        table[(0, j)].set_facecolor('#1F1F1F')
        table[(0, j)].set_text_props(weight='bold', color=GOLD)

    # ============ PANEL 2: 2D Scatter (Vocab vs Arith) ============
    ax2 = fig.add_subplot(2, 3, 2, facecolor=BG_COLOR)
    ax2.set_title('2. Two Dimensions', fontsize=16, color=TEXT_COLOR, pad=20)

    for name, scores in students.items():
        ax2.scatter(scores[0], scores[1], s=300, color=colors[name],
                   edgecolors=TEXT_COLOR, linewidths=2, zorder=3)
        ax2.annotate(name, (scores[0], scores[1]), fontsize=14, color=colors[name],
                    fontweight='bold', ha='center', va='center')

    # Draw diagonal trend line
    x_line = np.linspace(50, 95, 100)
    y_line = x_line  # Perfect diagonal
    ax2.plot(x_line, y_line, '--', color=GOLD, linewidth=3, alpha=0.7,
            label='Hidden pattern', zorder=2)

    ax2.set_xlabel('Vocabulary Score', fontsize=12, color=TEXT_COLOR)
    ax2.set_ylabel('Arithmetic Score', fontsize=12, color=TEXT_COLOR)
    ax2.set_xlim(45, 100)
    ax2.set_ylim(45, 100)
    ax2.grid(True, alpha=0.2, color=GRID_COLOR)
    ax2.tick_params(colors=TEXT_COLOR)
    ax2.legend(fontsize=10, facecolor=BG_COLOR, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR)

    # ============ PANEL 3: 3D Scatter ============
    ax3 = fig.add_subplot(2, 3, 3, projection='3d', facecolor=BG_COLOR)
    ax3.set_title('3. Three Dimensions', fontsize=16, color=TEXT_COLOR, pad=20)

    xs, ys, zs = [], [], []
    student_colors = []

    for name, scores in students.items():
        xs.append(scores[0])
        ys.append(scores[1])
        zs.append(scores[2])
        student_colors.append(colors[name])

        # Plot point
        ax3.scatter(scores[0], scores[1], scores[2], s=300,
                   color=colors[name], edgecolors=TEXT_COLOR, linewidths=2)

        # Label
        ax3.text(scores[0], scores[1], scores[2], name,
                fontsize=12, color=colors[name], fontweight='bold')

    # Draw 3D diagonal line
    line_points = np.linspace(50, 95, 10)
    ax3.plot(line_points, line_points, line_points,
            color=GOLD, linewidth=4, linestyle='--', label='g factor')

    ax3.set_xlabel('Vocabulary', fontsize=10, color=TEXT_COLOR)
    ax3.set_ylabel('Arithmetic', fontsize=10, color=TEXT_COLOR)
    ax3.set_zlabel('Memory', fontsize=10, color=TEXT_COLOR)
    ax3.tick_params(colors=TEXT_COLOR)
    ax3.xaxis.pane.fill = False
    ax3.yaxis.pane.fill = False
    ax3.zaxis.pane.fill = False
    ax3.view_init(elev=20, azim=45)

    # ============ PANEL 4: Correlation Heatmap ============
    ax4 = fig.add_subplot(2, 3, 4, facecolor=BG_COLOR)
    ax4.set_title('4. Everything Correlates', fontsize=16, color=TEXT_COLOR, pad=20)

    # Calculate correlation matrix
    data_matrix = np.array([scores for scores in students.values()])
    corr_matrix = np.corrcoef(data_matrix.T)

    im = ax4.imshow(corr_matrix, cmap='YlOrRd', vmin=0, vmax=1, aspect='auto')

    # Labels
    labels = ['Vocab', 'Arith', 'Memory']
    ax4.set_xticks(np.arange(3))
    ax4.set_yticks(np.arange(3))
    ax4.set_xticklabels(labels, color=TEXT_COLOR)
    ax4.set_yticklabels(labels, color=TEXT_COLOR)

    # Add correlation values
    for i in range(3):
        for j in range(3):
            text = ax4.text(j, i, f'{corr_matrix[i, j]:.2f}',
                          ha="center", va="center", color="black", fontweight='bold')

    plt.colorbar(im, ax=ax4, label='Correlation', fraction=0.046, pad=0.04)

    # ============ PANEL 5: 1D Projection (g factor) ============
    ax5 = fig.add_subplot(2, 3, 5, facecolor=BG_COLOR)
    ax5.set_title('5. Compression to 1D: The "g Factor"', fontsize=16, color=TEXT_COLOR, pad=20)

    # Calculate g factor (average of three scores)
    g_factors = {name: np.mean(scores) for name, scores in students.items()}

    # Create horizontal number line
    for name, g_value in g_factors.items():
        ax5.scatter(g_value, 0, s=500, color=colors[name],
                   edgecolors=TEXT_COLOR, linewidths=3, zorder=3)
        ax5.text(g_value, 0.15, name, fontsize=14, color=colors[name],
                fontweight='bold', ha='center')
        ax5.text(g_value, -0.15, f'{g_value:.1f}', fontsize=10,
                color=TEXT_COLOR, ha='center')

    # Number line
    ax5.axhline(0, color=TEXT_COLOR, linewidth=2)
    ax5.set_xlim(50, 95)
    ax5.set_ylim(-0.5, 0.5)
    ax5.set_xlabel('g factor (general cognitive ability)', fontsize=12, color=TEXT_COLOR)
    ax5.set_yticks([])
    ax5.tick_params(colors=TEXT_COLOR)
    ax5.spines['top'].set_visible(False)
    ax5.spines['right'].set_visible(False)
    ax5.spines['left'].set_visible(False)
    ax5.spines['bottom'].set_color(TEXT_COLOR)
    ax5.grid(True, alpha=0.2, axis='x', color=GRID_COLOR)

    # ============ PANEL 6: Key Insight ============
    ax6 = fig.add_subplot(2, 3, 6)
    ax6.axis('off')
    ax6.set_title('6. The Unsupervised Insight', fontsize=16, color=TEXT_COLOR, pad=20)

    insight_text = """
    From 3 variables to 1 latent factor:

    • Started with: 3 test scores per student
    • No "intelligence" column in data
    • Discovered: scores move together

    The pattern revealed a hidden dimension:

    General cognitive ability ("g factor")

    This compression preserves ~95% of
    the information with 67% fewer numbers.

    This is the essence of unsupervised learning:
    finding structure that was never labeled.
    """

    ax6.text(0.5, 0.5, insight_text,
            fontsize=11, color=TEXT_COLOR,
            ha='center', va='center',
            bbox=dict(boxstyle='round,pad=1', facecolor='#1F1F1F',
                     edgecolor=GOLD, linewidth=2),
            family='monospace', linespacing=1.8)

    plt.tight_layout()

    return fig


def create_animation_storyboard():
    """Create a storyboard showing key animation frames"""

    fig, axes = plt.subplots(2, 4, figsize=(24, 12), facecolor=BG_COLOR)
    fig.suptitle('Manim Animation Storyboard: "Discovering the g Factor"',
                 fontsize=20, color=TEXT_COLOR, y=0.98, fontweight='bold')

    frames = [
        "Frame 1:\nData table appears",
        "Frame 2:\nRows color-code\nby performance",
        "Frame 3:\nTable → 3D scatter\nTransformation",
        "Frame 4:\n3D points appear\nwith labels",
        "Frame 5:\nCamera rotates\nPattern emerges",
        "Frame 6:\nDiagonal line draws\n'g factor' label",
        "Frame 7:\nView along diagonal\nProjections shown",
        "Frame 8:\n1D number line\nFinal compression"
    ]

    for idx, (ax, frame_desc) in enumerate(zip(axes.flat, frames)):
        ax.set_facecolor(BG_COLOR)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')

        # Frame border
        rect = mpatches.FancyBboxPatch((0.5, 0.5), 9, 9,
                                       boxstyle="round,pad=0.1",
                                       edgecolor=GOLD, facecolor='#1A1A1A',
                                       linewidth=2)
        ax.add_patch(rect)

        # Frame number
        ax.text(1, 9, f"Frame {idx+1}", fontsize=14, color=GOLD,
               fontweight='bold')

        # Description
        ax.text(5, 5, frame_desc, fontsize=11, color=TEXT_COLOR,
               ha='center', va='center', linespacing=1.5)

        # Timing
        timing = f"{idx*2}-{idx*2+2}s"
        ax.text(9, 1, timing, fontsize=9, color=GRID_COLOR,
               ha='right')

    plt.tight_layout()

    return fig


if __name__ == "__main__":
    # Create main visualization
    print("Creating comprehensive visualization...")
    fig1 = create_complete_figure()
    fig1.savefig('/home/user/unsupervised-learning-lecs/animations/output/student_scores_analysis.png',
                 dpi=150, facecolor=BG_COLOR, edgecolor='none', bbox_inches='tight')
    print("✓ Saved: animations/output/student_scores_analysis.png")

    # Create storyboard
    print("\nCreating animation storyboard...")
    fig2 = create_animation_storyboard()
    fig2.savefig('/home/user/unsupervised-learning-lecs/animations/output/animation_storyboard.png',
                 dpi=150, facecolor=BG_COLOR, edgecolor='none', bbox_inches='tight')
    print("✓ Saved: animations/output/animation_storyboard.png")

    print("\n" + "="*60)
    print("SUCCESS! Visualizations created.")
    print("="*60)
    print("\nNext steps:")
    print("1. View the generated images in animations/output/")
    print("2. Install Manim locally: pip install manim")
    print("3. Run the Manim scene:")
    print("   manim animations/scenes/student_scores_3d.py SimpleTableToPoints -pql")
    print("   (or StudentScores3D for the full 3D version)")
    print("\nManim render options:")
    print("  -pql : Preview, quality=low (fast)")
    print("  -pqh : Preview, quality=high")
    print("  -pqk : Preview, quality=4K")
    print("="*60)
