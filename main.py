import os

chosen_roast = "Muse, your idea of 'managing' free cloud servers is asking them nicely if they'd like to be hoarded."
output_file_name = "entry.txt"
output_path = "" # Variable to store the determined path

# Attempt to create /output directory and set file path
try:
    os.makedirs("/output", exist_ok=True)
    output_path = os.path.join("/output", output_file_name)
    print(f"Attempting to write to: {output_path}")
except OSError:
    # Fallback to local directory
    os.makedirs("output", exist_ok=True)
    output_path = os.path.join("output", output_file_name)
    print(f"Attempting to write to: {output_path}")

try:
    with open(output_path, "w", encoding="utf-8") as f:
        content_to_write = chosen_roast + "\n"
        print(f"Content written: {content_to_write.strip()}")
        print(f"Character count of written content: {len(content_to_write)}")
        f.write(content_to_write)
    print(f"Successfully wrote to {output_path}")
except Exception as e:
    print(f"Error writing to file {output_path}: {e}")
