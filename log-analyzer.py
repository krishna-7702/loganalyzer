"""
Advanced Log Analyzer (Python)

Features:
- Extracts ERROR, WARNING, INFO using regex
- Counts frequency of messages
- Sorts by most frequent issues
- Saves report to file
- Takes user input for log file
- Handles file errors
"""

import re
from collections import Counter


def analyze_log(file_path):
    errors, warnings, infos = [], [], []

    try:
        with open(file_path, "r") as file:
            for line in file:
                match = re.search(r'(ERROR|WARNING|INFO): (.*)', line)

                if match:
                    log_type = match.group(1)
                    message = match.group(2).strip()

                    if log_type == "ERROR":
                        errors.append(message)
                    elif log_type == "WARNING":
                        warnings.append(message)
                    else:
                        infos.append(message)

    except FileNotFoundError:
        print("File not found. Please check the file name.")
        return [], [], []

    return errors, warnings, infos


def generate_report(errors, warnings, infos):
    error_count = Counter(errors)
    warning_count = Counter(warnings)
    info_count = Counter(infos)

    # Print to console
    print("=" * 40)
    print("      LOG ANALYSIS REPORT")
    print("=" * 40)

    print("\nTotal Errors:", len(errors))
    print("Error Frequency:")
    for error, count in error_count.most_common():
        print(error, "->", count)

    print("\n*******************************")

    print("\nTotal Warnings:", len(warnings))
    print("Warning Frequency:")
    for warning, count in warning_count.most_common():
        print(warning, "->", count)

    print("\n********************************")

    print("\nTotal Infos:", len(infos))
    print("Info Frequency:")
    for info, count in info_count.most_common():
        print(info, "->", count)


    # Save to file
    with open("report.txt", "w") as f:
        f.write("===== LOG ANALYSIS REPORT =====\n\n")

        f.write(f"Total Errors: {len(errors)}\n")
        f.write("Error Frequency:\n")
        for error, count in error_count.most_common():
            f.write(f"{error} -> {count}\n")
        
        f.write(f"\n*******************************\n")

        f.write(f"\nTotal Warnings: {len(warnings)}\n")
        f.write("Warning Frequency:\n")
        for warning, count in warning_count.most_common():
            f.write(f"{warning} -> {count}\n")

        f.write(f"\n*******************************\n")

        f.write(f"\nTotal Infos: {len(infos)}\n")
        f.write("Info Frequency:\n")
        for info, count in info_count.most_common():
            f.write(f"{info} -> {count}\n")

    print("\nReport saved as report.txt")


def main():
    log_file = input("Enter log file name : ")

    errors, warnings, infos = analyze_log(log_file)

    if errors or warnings or infos:
        generate_report(errors, warnings, infos)
    else:
        print("No data to analyze.")


if __name__ == "__main__":
    main()
