import os
import shutil
import argparse
import logging
from datetime import datetime

def setup_logger(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(message)s"
    )

def get_unique_name(dest_path):
    base, ext = os.path.splitext(dest_path)
    counter = 1

    while os.path.exists(dest_path):
        dest_path = f"{base}_{counter}{ext}"
        counter += 1

    return dest_path


def organize_files(folder_path, dry_run=False):

    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        if os.path.isdir(file_path):
            continue

        ext = os.path.splitext(filename)[1][1:].lower()

        if not ext:
            ext = "no_extension"

        target_folder = os.path.join(folder_path, ext)

 
        if not os.path.exists(target_folder):
            if not dry_run:
                os.makedirs(target_folder)

        dest_path = os.path.join(target_folder, filename)

        
        dest_path = get_unique_name(dest_path)

        if dry_run:
            print(f"[DRY RUN] Would move: {filename} -> {target_folder}")
        else:
            shutil.move(file_path, dest_path)
            logging.info(f"Moved {filename} -> {target_folder}")
            print(f"Moved {filename} -> {target_folder}")


def main():
    parser = argparse.ArgumentParser(description="File Organizer Script")

    parser.add_argument(
        "folder",
        help="Folder path to organize"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview actions without moving files"
    )

    args = parser.parse_args()

    log_file = f"file_organizer_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    setup_logger(log_file)

    organize_files(args.folder, args.dry_run)

    print("\nDone ✅")
    print(f"Log saved to: {log_file}")


if __name__ == "__main__":
    main()
