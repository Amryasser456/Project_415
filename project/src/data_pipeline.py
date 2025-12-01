import pandas as pd
import numpy as np
import warnings
from collections import Counter
warnings.filterwarnings('ignore')


# ================= LOAD DATA =================
def load_data(path):
    """
    Reads TSV file and returns a DataFrame
    """
    try:
        df = pd.read_csv(path, sep="\t", low_memory=False, dtype=str)
        print(f"✅ Data loaded. Shape: {df.shape}")
        return df
    except FileNotFoundError:
        print(f"❌ File not found: {path}")
        return None
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return None


# ================= CLEAN DATA =================
def clean_data(df):
    """
    Rename duplicates, select necessary columns, handle missing values
    """
    if df is None:
        print("❌ No DataFrame provided to clean.")
        return None

    try:
        # ---- Step 1: Rename duplicate DISEASE/TRAIT columns ----
        col_counts = Counter(df.columns)
        duplicates = [col for col, count in col_counts.items() if count > 1]

        if 'DISEASE/TRAIT' in duplicates:
            dis_cols_idx = [i for i, col in enumerate(df.columns) if col == 'DISEASE/TRAIT']
            sample1 = df.iloc[0, dis_cols_idx[0]]
            sample2 = df.iloc[0, dis_cols_idx[1]]
            print(f"\nSample values in DISEASE/TRAIT columns:\nColumn {dis_cols_idx[0]}: {sample1}\nColumn {dis_cols_idx[1]}: {sample2}")
            df.columns.values[dis_cols_idx[0]] = 'DISEASE_NAME'
            df.columns.values[dis_cols_idx[1]] = 'BP_POSITION'
            print("Renamed: DISEASE/TRAIT[0] -> DISEASE_NAME")
            print("Renamed: DISEASE/TRAIT[1] -> BP_POSITION")

        # ---- Step 2: Map columns ----
        column_mapping = {
            'DISEASE_NAME': 'DISEASE_NAME',
            'BP_POSITION': 'BP_POSITION',
            'CHR_ID': 'CHR_ID',
            'REGION': 'REGION',
            'MAPPED_GENE': 'MAPPED_GENE',
            'CONTEXT': 'CONTEXT',
            'INTERGENIC': 'INTERGENIC',
            'UPSTREAM_GENE_DISTANCE': 'UPSTREAM_GENE_DISTANCE',
            'DOWNSTREAM_GENE_DISTANCE': 'DOWNSTREAM_GENE_DISTANCE',
            'STRONGEST SNP-RISK ALLELE': 'STRONGEST_SNP_RISK_ALLELE',
            'SNPS': 'SNPS',
            'SNP_ID_CURRENT': 'SNP_ID',
            'RISK ALLELE FREQUENCY': 'RISK_ALLELE_FREQUENCY',
            'OR or BETA': 'EFFECT_SIZE',
            'P-VALUE': 'P_VALUE',
            'PVALUE_MLOG': 'PVALUE_MLOG',
            '95% CI (TEXT)': 'CI_95',
            'INITIAL SAMPLE SIZE': 'INITIAL_SAMPLE_SIZE',
            'REPLICATION SAMPLE SIZE': 'REPLICATION_SAMPLE_SIZE',
            'STUDY': 'STUDY',
            'JOURNAL': 'JOURNAL',
            'FIRST AUTHOR': 'FIRST_AUTHOR'
        }

        available_cols = []
        for col in column_mapping.keys():
            if col in df.columns:
                available_cols.append(col)
            else:
                matching = [c for c in df.columns if col.replace('_', ' ').lower() in c.lower() or col.lower() in c.lower()]
                if matching:
                    print(f"Found similar for '{col}': {matching[0]}")
                    column_mapping[matching[0]] = column_mapping[col]
                    available_cols.append(matching[0])

        print(f"\nAvailable columns for model: {len(available_cols)}/{len(column_mapping)}")

        # ---- Step 3: Create clean dataframe ----
        clean_df = pd.DataFrame()
        for orig_col, new_name in column_mapping.items():
            if orig_col in df.columns:
                clean_df[new_name] = df[orig_col]
            elif any(orig_col in col for col in df.columns):
                match = [col for col in df.columns if orig_col in col][0]
                clean_df[new_name] = df[match]

        # ---- Step 4: Handle missing values ----
        print("\nHandling missing values...")
        for col in clean_df.columns:
            if clean_df[col].dtype == 'object':
                if col in ['MAPPED_GENE', 'CONTEXT']:
                    clean_df[col] = clean_df[col].fillna('Unknown')
                elif col == 'DISEASE_NAME':
                    clean_df = clean_df.dropna(subset=['DISEASE_NAME'])
            else:
                clean_df[col] = clean_df[col].fillna(clean_df[col].median())

        print(f"After dropping missing DISEASE_NAME: {clean_df.shape}")

        return clean_df

    except Exception as e:
        print(f"❌ Error cleaning data: {e}")
        return None


# ================= MAIN =================
if __name__ == "__main__":
    path = r"C:\Users\Amr\Desktop\417\PythonProject\project\data\your_file.tsv"
    df = load_data(path)
    
    if df is None:
        exit()  # Stop script if file not found

    clean_df = clean_data(df)
    
    if clean_df is None:
        exit()  # Stop script if cleaning failed

    # ---- Step 5: Save cleaned data ----
    try:
        clean_df.to_csv('cleaned_gwas_data.csv', index=False)
        print(f"\n✅ Saved cleaned data to 'cleaned_gwas_data.csv'")
    except Exception as e:
        print(f"❌ Failed to save CSV: {e}")

    # ---- Step 6: Data summary ----
    try:
        print("\n=== DATA SUMMARY ===")
        print(f"Total samples: {len(clean_df)}")
        if 'DISEASE_NAME' in clean_df.columns:
            print(f"Unique diseases: {clean_df['DISEASE_NAME'].nunique()}")
        if 'MAPPED_GENE' in clean_df.columns:
            print(f"Unique genes: {clean_df['MAPPED_GENE'].nunique()}")

        print("\n=== SAMPLE OF CLEANED DATA ===")
        print(clean_df.head())

        if 'DISEASE_NAME' in clean_df.columns:
            print("\n=== TOP 10 DISEASES ===")
            top_diseases = clean_df['DISEASE_NAME'].value_counts().head(10)
            for disease, count in top_diseases.items():
                print(f"{disease}: {count} samples")
    except Exception as e:
        print(f"❌ Error displaying data summary: {e}")
