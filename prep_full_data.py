import pandas as pd
import json
import os

# INPUT: Your raw files with ALL genes
FILES_TO_PROCESS = [
    "\csvs\ExpressionLevels_KICH_KIRC.csv",
    "\csvs\ExpressionLevels_KICH_KIRP.csv",
    "\csvs\ExpressionLevels_KIRC_KIRP.csv"
]
METADATA_FILE = "metadata.json"
OUTPUT_FOLDER = "csvs"

def main():
    if not os.path.exists(METADATA_FILE):
        print("Error: metadata.json not found.")
        return

    with open(METADATA_FILE, 'r') as f:
        mapping = json.load(f)
    
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    for filename in FILES_TO_PROCESS:
        if not os.path.exists(filename):
            print(f"Skipping {filename} (Not found)")
            continue
            
        print(f"Preparing {filename} (Contains all genes)...")
        
        # 1. Read the full dataset
        df = pd.read_csv(filename, index_col=0)
        
        # 2. Transpose (Rows=Samples, Cols=Genes)
        df_T = df.transpose()
        
        # 3. Rename Barcodes to Labels (KICH, KIRC...)
        # If the barcode isn't in JSON, we keep the original name
        new_index = [mapping.get(x, x) for x in df_T.index]
        df_T.index = new_index
        
        # 4. Save to 'csvs' folder
        # We add '_TumorLabels' so the pipeline knows this is the prepared file
        base_name = filename.replace(".csv", "")
        output_path = f"{OUTPUT_FOLDER}/{base_name}_TumorLabels.csv"
        
        df_T.to_csv(output_path)
        print(f"  -> Saved prepared file: {output_path}")

if __name__ == "__main__":
    main()