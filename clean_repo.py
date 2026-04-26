import os
import shutil

junk_paths = [
    "week_13/__pycache__",
    "week_13/Utils/Classification/.ipynb_checkpoints",
    "week_13/Utils/monodepth/.ipynb_checkpoints",
    "week_13/Utils/background-removal/model/__pycache__",
    "week_13/Utils/background-removal/data/.ipynb_checkpoints",
    "week_13/Utils/background-removal/.ipynb_checkpoints",
    "week_13/Utils/Segmentation/.ipynb_checkpoints",
    "week_13/Utils/Detection/.ipynb_checkpoints",
    "week_13/.ipynb_checkpoints",
    "week_5/.ipynb_checkpoints",
    "week_15/.git",
    "week_11/.ipynb_checkpoints",
    "week_14/Explainable AI with OpenVINO Toolkit/.ipynb_checkpoints",
    "week_14/XAI using SHAP/.ipynb_checkpoints",
    "week_8/imgs/.ipynb_checkpoints",
    "week_8/.ipynb_checkpoints",
    "week_7/.ipynb_checkpoints",
    "week_3/.ipynb_checkpoints",
    "week_9/.ipynb_checkpoints",
    "week_10/.ipynb_checkpoints",
    "week_4/.ipynb_checkpoints",
    "week_12/__pycache__",
    "week_12/.ipynb_checkpoints"
]

for path in junk_paths:
    full_path = os.path.join(os.getcwd(), path)
    if os.path.exists(full_path):
        print(f"Deleting {full_path}...")
        if os.path.isdir(full_path):
            shutil.rmtree(full_path)
        else:
            os.remove(full_path)
    else:
        print(f"Path not found: {full_path}")
