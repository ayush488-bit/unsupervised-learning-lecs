# Unsupervised Learning Animations

3Blue1Brown-style animations for teaching unsupervised learning concepts.

## 📁 Project Structure

```
animations/
├── scenes/              # Manim animation scripts
│   ├── student_scores_3d.py      # Main 3D animation
│   └── demo_matplotlib.py        # Static demo (no Manim needed)
├── output/              # Generated videos and images
│   ├── student_scores_analysis.png
│   └── animation_storyboard.png
└── assets/              # Additional resources (images, data, etc.)
```

## 🎬 Available Scenes

### 1. StudentScores3D (Full 3D Animation)
**File:** `scenes/student_scores_3d.py`

A complete 3D animation showing the discovery of the "g factor" from student test scores.

**Sequence:**
1. Data table appears with color-coded rows
2. Table transforms into 3D scatter plot (Vocabulary × Arithmetic × Memory)
3. Camera rotates to reveal diagonal pattern
4. Diagonal line appears (the "g factor")
5. View rotates to look along diagonal
6. Points project onto diagonal
7. 1D number line shows compression result

**Duration:** ~20 seconds

### 2. SimpleTableToPoints (2D Version)
**File:** `scenes/student_scores_3d.py`

Simpler 2D animation focusing on Vocabulary vs Arithmetic scores.

**Duration:** ~10 seconds

## 🚀 Quick Start

### Option 1: View Static Visualizations (No Installation Required)

```bash
python animations/scenes/demo_matplotlib.py
```

This generates high-quality PNG visualizations showing all key concepts.

### Option 2: Render Full Manim Animations

#### Installation

1. **Install System Dependencies** (Ubuntu/Debian):
```bash
sudo apt-get update
sudo apt-get install -y \
    libcairo2-dev \
    libpango1.0-dev \
    ffmpeg \
    texlive-full
```

2. **Install Manim**:
```bash
pip install manim
```

#### Rendering

**Quick preview (low quality):**
```bash
cd /home/user/unsupervised-learning-lecs
manim animations/scenes/student_scores_3d.py SimpleTableToPoints -pql
```

**High quality:**
```bash
manim animations/scenes/student_scores_3d.py SimpleTableToPoints -pqh
```

**4K quality:**
```bash
manim animations/scenes/student_scores_3d.py StudentScores3D -pqk
```

**Render without preview:**
```bash
manim animations/scenes/student_scores_3d.py StudentScores3D -qh
```

#### Manim Flags Reference

- `-p` : Preview after rendering
- `-q` : Quality setting
  - `-ql` : Low quality (480p, fast)
  - `-qm` : Medium quality (720p)
  - `-qh` : High quality (1080p)
  - `-qk` : 4K quality (2160p)
- `-a` : Render all scenes in file
- `--format=gif` : Output as GIF instead of video

## 🎨 Animation Design Principles

### Visual Style (3Blue1Brown-inspired)

**Color Scheme:**
- Background: Dark (`#0F0F0F`)
- Text: White
- Accent: Gold (`#FFD700`)
- High performers: Green (`#83C167`)
- Low performers: Red (`#FC6255`)
- Medium performers: Yellow (`#FFC300`)

**Animation Principles:**
1. **Smooth transitions** - Use `Transform()` and `ReplacementTransform()`
2. **Progressive reveals** - Build complexity gradually
3. **Breathing room** - 1-2 second pauses after key insights
4. **Camera movement** - Rotate in 3D to reveal patterns
5. **Clear labels** - Always label axes and important features

### Scene Structure Template

```python
def construct(self):
    # 1. Setup and title (0-2s)
    self.show_title()
    self.wait(1)

    # 2. Introduce data (2-6s)
    self.show_data()
    self.wait(2)

    # 3. Transform/reveal pattern (6-12s)
    self.reveal_pattern()
    self.wait(2)

    # 4. Key insight (12-16s)
    self.show_insight()
    self.wait(2)

    # 5. Final message (16-20s)
    self.conclusion()
    self.wait(3)
```

## 📝 Creating New Scenes

### Basic Template

```python
from manim import *

class MyUnsupervisedScene(Scene):
    def construct(self):
        # Your animation here
        title = Text("My Concept", font_size=48)
        self.play(Write(title))
        self.wait(2)
```

### Running Your New Scene

```bash
manim animations/scenes/your_file.py MyUnsupervisedScene -pql
```

## 🎯 Next Scenes to Create

Based on your lecture script, here are suggested next animations:

### Scene 2: Spearman's Correlation Discovery
- Show correlation matrix heating up
- Reveal that all tests correlate with each other
- Extract the "g factor" as eigenvector

### Scene 3: Biology Clustering
- Show unlabeled plant measurements
- Points gradually cluster by color
- K-means or hierarchical clustering visualization

### Scene 4: Economic Time Series
- Multiple wavy indicator lines
- All move together (correlation)
- Extract single "economic health" factor via PCA

### Scene 5: Two Master Questions
- Split screen showing both paradigms:
  - Left: Dimensionality reduction (many vars → few factors)
  - Right: Clustering (many points → few groups)

## 📚 Resources

**Manim Documentation:**
- Official docs: https://docs.manim.community/
- Tutorial: https://docs.manim.community/en/stable/tutorials.html
- Examples: https://docs.manim.community/en/stable/examples.html

**3Blue1Brown:**
- Grant Sanderson's original Manim: https://github.com/3b1b/manim
- 3B1B videos: https://www.youtube.com/c/3blue1brown

**Learning Manim:**
- Theorem of Beethoven (tutorial series): https://www.youtube.com/channel/UCxiWCEdx7aY88bSEUgLOC6A
- Manim Discord community: https://discord.gg/manim

## 🔧 Troubleshooting

**Issue: LaTeX not rendering**
```bash
# Install full TeX distribution
sudo apt-get install texlive-full
```

**Issue: Video won't play**
- Ensure ffmpeg is installed: `ffmpeg -version`
- Try outputting as GIF: `--format=gif`

**Issue: Slow rendering**
- Use lower quality for testing: `-ql`
- Disable preview during render: remove `-p` flag
- Cache partial renders: `--flush_cache=False`

**Issue: Import errors**
- Verify Manim installation: `manim --version`
- Check Python version: `python --version` (3.8+ required)

## 💡 Tips for 3B1B Style

1. **Start simple, build complexity**
   - Don't show everything at once
   - Each scene should teach ONE concept

2. **Use analogies and metaphors**
   - Physical examples (gym fitness, plant species)
   - Everyday scenarios before math

3. **Emphasize intuition over formulas**
   - Show the "why" before the "how"
   - Visual proof > algebraic proof

4. **Strategic camera work**
   - In 3D: rotate to reveal hidden patterns
   - Zoom in/out for emphasis
   - Fixed frame for text overlays

5. **Sound design matters**
   - Background music: subtle, ambient
   - Sound effects: gentle pops, whooshes
   - Silence: use strategically for emphasis

## 📊 Example Output

Run the demo to see:
1. **student_scores_analysis.png** - 6-panel comprehensive visualization
2. **animation_storyboard.png** - Frame-by-frame animation plan

```bash
python animations/scenes/demo_matplotlib.py
```

Output saved to `animations/output/`

## 🎓 Pedagogical Notes

**For Section 1.1.3 (Student Scores):**

**Learning Objectives:**
1. Understand what "latent variable" means intuitively
2. See dimensionality reduction in action (3D → 1D)
3. Grasp that structure can exist without labels

**Key Moments:**
- Surprise: All scores move together (0:05)
- Insight: Points lie on diagonal (0:12)
- Compression: 3 numbers → 1 factor (0:18)

**Narration Tips:**
- Pause after showing 3D scatter (let viewer orient)
- Emphasize "We never measured g directly"
- End with: "This is unsupervised learning"

---

**Created:** 2025-11-27
**Author:** Claude Code
**Purpose:** Teaching unsupervised learning through visual storytelling
**Inspired by:** 3Blue1Brown (Grant Sanderson)
