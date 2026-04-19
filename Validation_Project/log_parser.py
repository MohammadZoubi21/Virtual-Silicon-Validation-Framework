import os

def analyze_logs(file_path):
    # Check if log file exists
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found!")
        return

    # Initialize counters and error tracking
    total_tests = 0
    passed_tests = 0
    failed_tests = 0
    errors_list = []

    # Open and process the log file line by line
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
        for line in file:
            # Filter lines containing hardware hex values (0x)
            if "0x" in line:
                total_tests += 1
                
                # Categorize results based on Log Levels (INFO/ERROR)
                if "- INFO -" in line:
                    passed_tests += 1
                elif "- ERROR -" in line:
                    failed_tests += 1
                    errors_list.append(line.strip())

    # --- VALIDATION REPORT GENERATION ---
    print("\n" + "="*40)
    print("      INTEL VALIDATION REPORT (Final)")
    print("="*40)
    print(f"Total Hardware Checks: {total_tests}")
    print(f"Passed Operations:    {passed_tests} ✅")
    print(f"Failed Operations:    {failed_tests} ❌")
    print("="*40)

    # Detailed Error Log Summary
    if errors_list:
        print("\nCritical Failures Found:")
        for err in errors_list:
            print(f"-> {err}")
    print("="*40 + "\n")

if __name__ == "__main__":
    analyze_logs("validation_results.log")