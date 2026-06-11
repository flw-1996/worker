import os

import re

import sys

import time

from datetime import datetime

# Regular expression to match data in each line

line_pattern = re.compile(r'\[AllocInd\] sfn: (\d+) Du_timestamp: \[(.*?)\] ci\.Timestamp: \[.*?\]')

def extract_ip_port(filename):

    """Extract IP and port number from filename"""

    match = re.match(r'(\d+\.\d+\.\d+\.\d+)_port(\d+)\.txt', filename)

    if match:

        return match.group(1), match.group(2)  # Return IP and port

    return None, None

def is_file_stable(filename, check_interval=1, stable_checks=3):

    """Check if file has stopped being modified (is stable)"""

    if not os.path.exists(filename):

        return False

    # Check file size multiple times to confirm it's stable

    sizes = []

    for _ in range(stable_checks):

        sizes.append(os.path.getsize(filename))

        time.sleep(check_interval)

    # Return True if all size checks are equal and file is not empty

    return len(set(sizes)) == 1

def wait_for_files(filenames, timeout=300, check_interval=5):

    """Wait for all files to be ready for processing"""

    start_time = time.time()

    remaining_files = set(filenames)

    print(f"Monitoring file readiness, waiting for {len(filenames)} files...")

    while remaining_files:

        current_time = time.time()

        if current_time - start_time > timeout:

            print(f"Timeout: These files didn't become ready within {timeout} seconds: {remaining_files}")

            return False

        ready_files = set()

        for filename in remaining_files:

            if is_file_stable(filename):

                ready_files.add(filename)

                print(f"File {filename} is ready")

        remaining_files -= ready_files

        if remaining_files:

            print(f"Waiting for {len(remaining_files)} remaining files...")

            time.sleep(check_interval)

    print("All input files are ready")

    return True

def process_data(input_files, output_file):

    """Process data and generate output file"""

    all_data = []

    # Read and parse data from all files

    for file in input_files:

        ip, port = extract_ip_port(file)

        if not ip or not port:

            print(f"Warning: Could not extract IP and port from filename {file}, skipping")

            continue

        try:

            with open(file, 'r') as f:

                print(f"Processing file: {file}")

                for line_num, line in enumerate(f, 1):

                    match = line_pattern.match(line)

                    if match:

                        sfn = match.group(1)

                        du_timestamp = match.group(2)

                        all_data.append((ip, port, sfn, du_timestamp))

                    else:

                        print(f"Warning: Line {line_num} in file {file} doesn't match expected format")

        except Exception as e:

            print(f"Error: Failed to read file {file}: {e}")

            return False

    if not all_data:

        print("Error: No valid data extracted from input files")

        return False

    # Sort data by timestamp

    try:

        print("Sorting data by timestamp...")

        all_data.sort(key=lambda x: datetime.strptime(x[3], '%Y-%m-%d %H:%M:%S.%f'))

    except Exception as e:

        print(f"Error: Failed to sort data: {e}")

        return False

    # Write to output file

    try:

        with open(output_file, 'w') as f:

            print(f"Writing output file: {output_file}")

            for data in all_data:

                f.write(f"IP:{data[0]},Port:{data[1]},SFN:{data[2]},DuTimestamp:{data[3]}\n")

        print(f"Processing complete, results saved to {output_file}")

        return True

    except Exception as e:

        print(f"Error: Failed to write output file: {e}")

        return False

if __name__ == "__main__":

    # Check command line arguments

    if len(sys.argv) < 3:

        print("Usage: python script.py <output_file> <input_file1> [input_file2] ...")

        print("Example: python merge_data.py output.txt input1.txt input2.txt input3.txt")

        sys.exit(1)

    output_file = sys.argv[1]

    input_files = sys.argv[2:]

    print(f"Output file: {output_file}")

    print(f"Input files({len(input_files)}): {', '.join(input_files)}")

    # Verify input files exist

    missing_files = [f for f in input_files if not os.path.exists(f)]

    if missing_files:

        print(f"Error: These input files don't exist: {', '.join(missing_files)}")

        sys.exit(1)

    # Wait for files to be ready

    if not wait_for_files(input_files):

        sys.exit(1)

    # Process data

    if not process_data(input_files, output_file):

        sys.exit(1)

    print("Script completed successfully")

    sys.exit(0)