import os
import shutil

# ============================================================
# 请修改以下两个路径 / Please update the two paths below:
# ============================================================
SCREENSHOT_DIR = "/path/to/screenshot"   # screenshot 文件夹路径
NEW_DATA_DIR   = "/path/to/new_data"     # new data 文件夹路径
# ============================================================

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".webp"}


def collect_images(folder):
    """Return sorted list of image file paths in folder."""
    images = []
    for fname in sorted(os.listdir(folder)):
        ext = os.path.splitext(fname)[1].lower()
        if ext in IMAGE_EXTENSIONS:
            images.append(os.path.join(folder, fname))
    return images


def merge_and_rename():
    # Collect images from both directories
    screenshot_images = collect_images(SCREENSHOT_DIR)
    new_data_images   = collect_images(NEW_DATA_DIR)

    all_images = screenshot_images + new_data_images
    total = len(all_images)

    if total > 100000:
        raise ValueError(f"Too many images ({total}). Maximum supported is 100000 (00000–99999).")

    # Use a temporary subfolder to avoid name collisions during renaming
    tmp_dir = os.path.join(SCREENSHOT_DIR, "_tmp_merge")
    os.makedirs(tmp_dir, exist_ok=True)

    try:
        for idx, src_path in enumerate(all_images):
            dest_name = f"{idx:05d}.jpg"
            dest_path = os.path.join(tmp_dir, dest_name)
            shutil.copy2(src_path, dest_path)
            print(f"Copied: {src_path}  ->  {dest_name}")

        # Remove original images from SCREENSHOT_DIR (not subdirs)
        for fname in os.listdir(SCREENSHOT_DIR):
            fpath = os.path.join(SCREENSHOT_DIR, fname)
            if os.path.isfile(fpath):
                ext = os.path.splitext(fname)[1].lower()
                if ext in IMAGE_EXTENSIONS:
                    os.remove(fpath)

        # Move renamed files back into SCREENSHOT_DIR
        for fname in os.listdir(tmp_dir):
            shutil.move(os.path.join(tmp_dir, fname), os.path.join(SCREENSHOT_DIR, fname))

    finally:
        # Clean up temp folder
        if os.path.isdir(tmp_dir):
            shutil.rmtree(tmp_dir)

    print(f"\nDone! {total} image(s) saved to: {SCREENSHOT_DIR}")


if __name__ == "__main__":
    merge_and_rename()
