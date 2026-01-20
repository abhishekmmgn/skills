import os
import re

def clean_skill_files(root_dir="."):
    # 1.  ? matches an optional leading space.
    # 2. \[cite_start\] matches the start tag.
    # 3. \[cit[ey]:[^\]]+\] matches OR [city: ...] and everything inside.
    citation_pattern = r' ?\[cite_start\]| ?\[cit[ey]:[^\]]+\]'
    
    files_processed = 0
    
    print(f"Scanning for SKILL.md files in: {os.path.abspath(root_dir)}")
    
    for root, dirs, files in os.walk(root_dir):
        if "SKILL.md" in files:
            file_path = os.path.join(root, "SKILL.md")
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # We use re.sub to replace the matched patterns with an empty string
                new_content = re.sub(citation_pattern, '', content)
                
                if content != new_content:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"Successfully cleaned: {file_path}")
                    files_processed += 1
                else:
                    print(f"No matches found in: {file_path}")
                    
            except Exception as e:
                print(f"Error reading {file_path}: {e}")

    print(f"\nTask complete. {files_processed} files updated.")

if __name__ == "__main__":
    clean_skill_files(".")
