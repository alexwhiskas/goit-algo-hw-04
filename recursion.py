import os
import shutil
import argparse


def get_unique_filename(dst_path):
    """
    If a file with the same name already exists — adds suffix (_1), (_2), ...
    """
    base, ext = os.path.splitext(dst_path)
    counter = 1
    while os.path.exists(dst_path):
        dst_path = f"{base}_({counter}){ext}"
        counter += 1
    return dst_path


def copy_and_sort_files(src_dir: str, dst_dir: str, replace_existing: bool) -> None:
    """
    Recursively walks through src_dir,
    copies files into dst_dir and groups them by file extensions.
    """
    try:
        for item in os.listdir(src_dir):
            src_path = os.path.join(src_dir, item)

            # Process directories recursively
            if os.path.isdir(src_path):
                copy_and_sort_files(src_path, dst_dir, replace_existing)

            # Process regular files
            elif os.path.isfile(src_path):
                _, ext = os.path.splitext(item)
                ext = ext[1:].lower() if ext else "no_extension"

                target_subdir = os.path.join(dst_dir, ext)
                os.makedirs(target_subdir, exist_ok=True)

                dst_path = os.path.join(target_subdir, item)

                # Handle duplicate filenames
                if os.path.exists(dst_path):
                    if replace_existing:
                        print(f"[REPLACE] {dst_path}")
                    else:
                        dst_path = get_unique_filename(dst_path)
                        print(f"[DUPLICATE] Перейменовано у {os.path.basename(dst_path)}")

                try:
                    shutil.copy2(src_path, dst_path)
                    print(f"[OK] {src_path} -> {dst_path}")
                except Exception as e:
                    print(f"[ERROR] Не вдалося скопіювати {src_path}: {e}")

    except PermissionError as e:
        print(f"[ACCESS ERROR] Немає доступу до {src_dir}: {e}")
    except FileNotFoundError as e:
        print(f"[NOT FOUND] {src_dir} не існує: {e}")
    except Exception as e:
        print(f"[UNKNOWN ERROR] {src_dir}: {e}")


def ask_user_preference():
    """
    Ask user whether to replace existing files or create duplicates.
    Returns True if user wants to replace, False otherwise.
    """
    while True:
        choice = input(
            "Як будемо вирішувати конфлікти? Бажаєте (R)замінювати чи (C)створювати копії з новою назвою? [R/C]: "
        ).strip().lower()
        if choice in ("r", "replace"):
            return True
        elif choice in ("c", "create"):
            return False
        else:
            print("Будь ласка, введіть R (замінювати) або C (створювати копії).")


def main():
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання та групування файлів за розширенням"
    )
    parser.add_argument("src", help="Шлях до вихідної директорії")
    parser.add_argument(
        "dst",
        nargs="?",
        default="dist",
        help="Шлях до директорії призначення (за замовчуванням: dist)",
    )

    args = parser.parse_args()

    # Validate source directory existence
    if not os.path.exists(args.src):
        print(f"[ERROR] Вихідної директорії {args.src} не існує.")
        return

    # Create destination directory if not exists
    os.makedirs(args.dst, exist_ok=True)

    # Ask user for duplicate-handling preference
    replace_existing = ask_user_preference()

    # Start recursive copy & sort
    copy_and_sort_files(args.src, args.dst, replace_existing)


if __name__ == "__main__":
    main()