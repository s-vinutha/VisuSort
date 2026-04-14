import os
from pathlib import Path
from PIL import Image
import imagehash
import shutil

def move_similar_recursive(source_path, output_path, threshold=5):
    src = Path(source_path)
    dst = Path(output_path)

    if not dst.exists():
        dst.mkdir(parents=True)

    master_hashes = []
    processed_count = 0
    moved_count = 0

    print(f"🚀 Deep Scanning: {src}")

    valid_extensions = ('.png', '.jpg', '.jpeg', '.webp', '.bmp')
    
    # .rglob('*') finds files in the main folder AND all subfolders
    for img_file in src.rglob('*'):
        if img_file.is_file() and img_file.suffix.lower() in valid_extensions:
            try:
                # Skip files already in the destination folder if it's inside source
                if dst in img_file.parents:
                    continue

                processed_count += 1
                
                with Image.open(img_file) as img:
                    current_hash = imagehash.phash(img)

                is_duplicate = False
                for h in master_hashes:
                    if current_hash - h <= threshold:
                        is_duplicate = True
                        break
                
                if is_duplicate:
                    # Move to flat destination
                    target_path = dst / img_file.name
                    
                    # If a file with the same name exists in destination, rename it
                    counter = 1
                    while target_path.exists():
                        target_path = dst / f"{img_file.stem}_{counter}{img_file.suffix}"
                        counter += 1
                    
                    shutil.move(str(img_file), str(target_path))
                    moved_count += 1
                    print(f"[CUT] Found similar: {img_file.relative_to(src)} -> Moved")
                else:
                    master_hashes.append(current_hash)
                    
            except Exception as e:
                print(f"❌ Error processing {img_file.name}: {e}")

    print("-" * 30)
    print(f"✅ Deep Scan Finished!")
    print(f"Total Images Analyzed: {processed_count}")
    print(f"Unique Images Kept in Source: {len(master_hashes)}")
    print(f"Similar Images Moved: {moved_count}")

# --- SETTINGS ---
SOURCE = r'F:\from vishal PC\mobile photos\PHOTOS\college\vidya jyothi'
DESTINATION = r'E:\projects and flies\sorted_similar_photos'

if __name__ == "__main__":
    move_similar_recursive(SOURCE, DESTINATION, threshold=5)