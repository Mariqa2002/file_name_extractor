import os

def extract_to_requirements(folder_path, output_file="requirements.txt"):
    packages = []

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path) and filename.endswith(".whl"):
            package_name = filename.split("-", 1)[0]
            packages.append(package_name)

    # Write results to requirements.txt
    with open(output_file, "w", encoding="utf-8") as f:
        for package in sorted(set(packages)):
            f.write(f"{package}\n")


if __name__ == "__main__":
    folder = r"\\utilities\Utilities\DFU Scripts\Python Modules\offline_packages"  # change this
    extract_to_requirements(folder)