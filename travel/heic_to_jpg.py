"""將HEIC檔轉JPG檔"""

import os
import shutil
from typing import Text

from PIL import Image
from pillow_heif import register_heif_opener

# 註冊 HEIF 檔案的處理器
register_heif_opener()


def convert_to_jpg(input_file: Text, output_file: Text):
    """將 HEIC 檔案轉換成 JPG

    Args:
        input_file (Text): 來源路徑
        output_file (Text): 輸出路徑
    """
    try:
        img = Image.open(input_file)
        img = img.convert("RGB")
        img.save(output_file, "JPEG", quality=95)
        print(
            f"🟢 Converted: {os.path.basename(input_file)} → {os.path.basename(output_file)}"
        )
    except Exception as e:
        print(f"❌ Error converting {input_file}: {e}")


def copy_jpg_file(input_file: Text, output_file: Text):
    """將 JPG 檔案複製到目標資料夾

    Args:
        input_file (Text): 來源路徑
        output_file (Text): 輸出路徑
    """
    try:
        shutil.copy2(input_file, output_file)
        print(
            f"📄 Copied: {os.path.basename(input_file)} → {os.path.basename(output_file)}"
        )
    except Exception as e:
        print(f"❌ Error copying {input_file}: {e}")


def process_day_folder(day_folder_path: Text):
    """處理每一天的資料夾（例如：第一天、第二天...）

    Args:
        day_folder_path (Text): 第X天的資料夾
    """
    jpg_folder = os.path.join(day_folder_path, "JPG")

    # 若沒有 JPG 資料夾，則建立
    if not os.path.exists(jpg_folder):
        os.makedirs(jpg_folder)
        print(f"📁 建立資料夾: {jpg_folder}")

    # 遍歷該資料夾中的所有檔案
    for root, _, files in os.walk(day_folder_path):
        # 跳過 JPG 資料夾自身，避免重複處理
        if root == jpg_folder:
            continue

        for file in files:
            file_ext = os.path.splitext(file.lower())[1]
            input_file = os.path.join(root, file)

            # 輸出路徑（放在 JPG 子資料夾內）
            output_file = os.path.join(jpg_folder, os.path.splitext(file)[0] + ".jpg")

            if file_ext == ".heic":
                convert_to_jpg(input_file, output_file)
            elif file_ext in [".jpg", ".jpeg"]:
                # 避免自己複製自己
                if os.path.abspath(input_file) != os.path.abspath(output_file):
                    copy_jpg_file(input_file, output_file)


def main():
    script_directory = os.path.dirname(os.path.abspath(__file__))  # 當前「旅遊」資料夾

    for day_folder in os.listdir(script_directory):
        day_folder_path = os.path.join(script_directory, day_folder)

        if os.path.isdir(day_folder_path):
            print(f"\n🌄 處理資料夾：{day_folder}")
            process_day_folder(day_folder_path)


if __name__ == "__main__":
    main()
