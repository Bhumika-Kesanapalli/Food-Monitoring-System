import os
import shutil

base_path = "dataset"
splits = ["train", "valid", "test"]

for split in splits:
    split_path = os.path.join(base_path, split)
    images_path = os.path.join(split_path, "images")
    labels_path = os.path.join(split_path, "labels")

    # Create images/ and labels/ folders
    os.makedirs(images_path, exist_ok=True)
    os.makedirs(labels_path, exist_ok=True)

    # Move image files into images/
    for file in os.listdir(split_path):
        if file.lower().endswith((".jpg", ".jpeg", ".png")):
            old_path = os.path.join(split_path, file)
            new_path = os.path.join(images_path, file)
            shutil.move(old_path, new_path)

    print(f"✅ Organized {split} images")
