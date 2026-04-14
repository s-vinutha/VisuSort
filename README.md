# VisuSort 📸

VisuSort is a Python-based automation tool designed to declutter photo libraries by identifying and moving visually similar images (burst shots, slight variations, and duplicates). 

Unlike standard file-hashers that only find exact binary copies, VisuSort uses **Perceptual Hashing (pHash)** to mimic human vision, identifying photos that look the same even if they vary in size, format, or minor details.

## 🚀 Features
- **Perceptual Analysis:** Uses 64-bit DCT-based hashing to find structural similarities.
- **Recursive Scanning:** Deep scans folders and all subfolders automatically.
- **Adjustable Sensitivity:** Customizable Hamming Distance threshold to define "similarity."
- **Safe Sorting:** Moves similar images to a destination folder instead of deleting them.
- **Collision Handling:** Automatically renames files in the destination to prevent overwriting.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Libraries:** - `Pillow` (Image processing)
  - `ImageHash` (Perceptual hashing logic)
  - `Pathlib` (Robust cross-platform path handling)

## 📋 How It Works
The software generates a "fingerprint" for every image. It keeps the first unique version of a photo in the source folder and "cuts and pastes" any similar variations into a designated destination folder.



## ⚙️ Installation & Usage
1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/VisuSort.git](https://github.com/YOUR_USERNAME/VisuSort.git)
