import os

main_folder = r"C:\Users\ADMIN\Desktop\Rishika_school\brands"

for sub in os.listdir(main_folder):
    sub_path = os.path.join(main_folder, sub)
    if os.path.isdir(sub_path):
        files = os.listdir(sub_path)
        
        output_filename = "combined.txt"
        output_path = os.path.join(sub_path, output_filename)
        
        with open(output_path, 'w', encoding='utf-8') as outfile:
            for fname in files:
                file_path = os.path.join(sub_path, fname)
                
                if file_path == output_path:
                    continue
                
                if os.path.isfile(file_path):
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        content = infile.read()
                        outfile.write(content)
                        outfile.write("\n\n")
        
        print(f"Combined {len(files)} files in folder '{sub}' into {output_filename}")
