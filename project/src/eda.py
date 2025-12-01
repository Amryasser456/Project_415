import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_eda(df, target_column="DISEASE/TRAIT"):
    print(df.describe())

    # Target Distribution
    plt.figure(figsize=(6,4))
    sns.countplot(x=df[target_column])
    plt.title("Target Distribution")
    plt.show()

    # Correlation Heatmap (numeric only)
    plt.figure(figsize=(10,6))
    sns.heatmap(df.select_dtypes(include=['float64', 'int64']).corr(), annot=True)
    plt.title("Correlation Heatmap")
    plt.show()

if __name__ == "__main__":
    df = pd.read_csv("data/your_file.tsv", sep="\t")
    generate_eda(df)
