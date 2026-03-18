import os


def merge_py_files(root_folder: str, output_file: str):
    """
    Recursively finds all .pu files and merges them into one file.
    Each file's name and path are written before its content.
    """

    with open(output_file, 'w', encoding='utf-8') as outfile:

        for dirpath, _, filenames in os.walk(root_folder):
            for filename in filenames:

                if filename.lower().endswith(".py"):
                    file_path = os.path.join(dirpath, filename)

                    try:
                        with open(file_path, 'r', encoding='utf-8') as infile:

                            # Header
                            outfile.write("\n" + "=" * 60 + "\n")
                            outfile.write(f"FILE: {filename}\n")
                            outfile.write(f"PATH: {file_path}\n")
                            outfile.write("=" * 60 + "\n\n")

                            # Content
                            outfile.write(infile.read())
                            outfile.write("\n\n")

                    except Exception as e:
                        print(f"[ERROR] Could not read {file_path}: {e}")


if __name__ == "__main__":
    # 🔹 CHANGE THESE PATHS
    root_folder = r"C:\Users\mirol\Documents\GitHub\Mirolla_AI2640\Tasks\Task_4\mini_numpy" 
    output_file = "merged_output.txt"

    merge_py_files(root_folder, output_file)

    print(f"\n✅ Merging complete! Output saved to: {output_file}")