#!/bin/bash

# Exit on error
set -e

echo "🚀 Starting Computer Vision Project Setup..."

# 1. Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# 2. Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# 3. Install dependencies
echo "🛠️ Installing dependencies from requirements.txt..."
pip install --upgrade pip
pip install -r requirements.txt

# 4. Download Large Model Weights
echo "📥 Checking for model weights..."

# YOLOv3 Weights
YOLO_PATH="week_10/Week_10_Dependencies/yolov3.weights"
if [ ! -f "$YOLO_PATH" ]; then
    echo "🛰️ Downloading YOLOv3 weights (237MB)..."
    mkdir -p "$(dirname "$YOLO_PATH")"
    curl -L https://pjreddie.com/media/files/yolov3.weights -o "$YOLO_PATH"
else
    echo "✅ YOLOv3 weights already present."
fi

# MiDaS Weights (Optional/Common in CV)
MIDAS_PATH="week_13/Utils/monodepth/model/MiDaS_small.bin"
if [ ! -f "$MIDAS_PATH" ]; then
    echo "🛰️ Note: MiDaS weights were detected as missing. If you need them for Week 13, ensure they are placed in $MIDAS_PATH"
fi

echo "✨ Setup complete! You can now start exploring the notebooks."
echo "💡 Tip: Use 'source venv/bin/activate' before running your notebooks."
