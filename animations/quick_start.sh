#!/bin/bash
# Quick Start Script for Unsupervised Learning Animations
# Usage: ./quick_start.sh [scene_name] [quality]

set -e

echo "================================================"
echo "  Unsupervised Learning Animation Quick Start"
echo "================================================"
echo ""

# Default values
SCENE=${1:-SimpleTableToPoints}
QUALITY=${2:-l}

# Check if manim is installed
if ! command -v manim &> /dev/null; then
    echo "❌ Manim not found!"
    echo ""
    echo "Installing Manim and dependencies..."
    echo ""

    # Install system dependencies (Ubuntu/Debian)
    if command -v apt-get &> /dev/null; then
        echo "📦 Installing system packages..."
        sudo apt-get update
        sudo apt-get install -y libcairo2-dev libpango1.0-dev ffmpeg
    fi

    # Install Python packages
    echo "🐍 Installing Python packages..."
    pip install -r requirements.txt

    echo ""
    echo "✅ Installation complete!"
    echo ""
fi

# Check Manim version
MANIM_VERSION=$(manim --version | head -n 1)
echo "✓ $MANIM_VERSION"
echo ""

# Available scenes
echo "📋 Available scenes:"
echo "  1. SimpleTableToPoints   - 2D visualization (recommended for first run)"
echo "  2. StudentScores3D       - Full 3D animation"
echo ""

echo "🎬 Rendering scene: $SCENE"
echo "📊 Quality: $QUALITY (l=low, m=medium, h=high, k=4K)"
echo ""

# Create output directory if it doesn't exist
mkdir -p output

# Render the scene
echo "🎨 Rendering..."
manim scenes/student_scores_3d.py $SCENE -pq$QUALITY

echo ""
echo "================================================"
echo "✅ Done! Video saved to:"
echo "   media/videos/student_scores_3d/[quality]/"
echo "================================================"
echo ""
echo "💡 Tips:"
echo "  - Try different quality: ./quick_start.sh $SCENE h"
echo "  - Render 3D version: ./quick_start.sh StudentScores3D l"
echo "  - View static demo: python scenes/demo_matplotlib.py"
echo ""
