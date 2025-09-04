import pandas as pd
import matplotlib.pyplot as plt

def analyze_results(file_path):
    df = pd.read_csv(file_path)  # columns: Name, Subject, Marks

    print("Average Marks:", df['Marks'].mean())
    print("Highest Marks:", df['Marks'].max())
    print("Lowest Marks:", df['Marks'].min())

    pass_count = (df['Marks'] >= 40).sum()
    fail_count = (df['Marks'] < 40).sum()
    print(f"Pass: {pass_count}, Fail: {fail_count}")

    top_students = df.sort_values(by="Marks", ascending=False).head(5)
    print("\nTop 5 Students:\n", top_students[['Name', 'Marks']])

    # Plot top 10 students
    df.sort_values('Marks', ascending=False).head(10).plot(
        x='Name', y='Marks', kind='bar', title='Top 10 Student Scores')
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    file_path = input("Enter CSV file path: ")
    analyze_results(file_path)
