# file_exception_handler.py

def process_file(input_filename, output_filename):
    try:
        # Step 1: Read file
        with open(input_filename, 'r', encoding='utf-8') as infile:
            content = infile.read()

        # Step 2: Count lines, words, characters
        lines = content.splitlines()
        words = content.split()
        char_count = len(content)

        # Step 3: Convert to uppercase
        content_upper = content.upper()

        # Step 4: Write processed data to output file
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            outfile.write("=== PROCESSED TEXT ===\n")
            outfile.write(content_upper + "\n\n")
            outfile.write(f"Line Count: {len(lines)}\n")
            outfile.write(f"Word Count: {len(words)}\n")
            outfile.write(f"Character Count: {char_count}\n")

        print(f"✅ Processing complete! '{output_filename}' created successfully.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' does not exist.")
    except PermissionError:
        print(f"❌ Error: Permission denied when accessing the file.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")


# Main program
if __name__ == "__main__":
    process_file("input.txt", "output.txt")
