import tkinter as tk
from tkinter import filedialog
from collections import Counter


def analyze_file():
    file_path = filedialog.askopenfilename(
        title="Select a Text File",
        filetypes=[("Text Files", "*.txt")]
    )

    if not file_path:
        print("❌ No file selected!")
        return

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()

        lines = text.split("\n")
        words = text.lower().replace(",", "").replace(".", "").split()

        line_count = len(lines)
        word_count = len(words)
        char_count = len(text)

        word_freq = Counter(words)
        common_words = word_freq.most_common(10)

        print("\n========== FILE ANALYSIS ==========")
        print(f"File: {file_path}")
        print("------------------------------------")
        print(f"Total Lines      : {line_count}")
        print(f"Total Words      : {word_count}")
        print(f"Total Characters : {char_count}")
        print("------------------------------------")
        print("Top 10 Most Common Words:")
        print("------------------------------------")

        for word, count in common_words:
            print(f"{word} : {count} times")

    except Exception as e:
        print("❌ Error:", e)


# UI Window to select file
root = tk.Tk()
root.title("Word Count Tool")
root.geometry("300x120")

text_lbl = tk.Label(root, text="Click below to select a text file")
text_lbl.pack(pady=10)

btn = tk.Button(root, text="Select File", command=analyze_file)
btn.pack(pady=10)

root.mainloop()
