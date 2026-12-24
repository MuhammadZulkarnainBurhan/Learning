import numpy as np
import tkinter as tk
from tkinter import filedialog
import json
tkinter = tk.Tk()
tkinter.withdraw()
tkinter.attributes('-topmost',True)

vocabfilepath = filedialog.askopenfilename(
    title="Select your vocabulary",
    filetypes=[("JSON files", "*.json"),("All files", "*.*")]
)
if vocabfilepath:
    with open(vocabfilepath, "r", encoding="utf-8") as file:
        vocab = json.load(file)
    print(f"Selected {vocabfilepath}. vocab size is {len(vocab)}")
else: 
    print('File selection cancelled.')

vocabsize = len(vocab)
dimensions = int(input("Dimensions?: "))
filename = input('Save as?: ')
embeddings = (np.random.randn(vocabsize,dimensions) * 0.01).astype(np.float32)
print(f'Succesful, the embeddings dimensions are: {embeddings.shape}, embeddings length: {len(embeddings)}')
np.save(filename + '.npy',embeddings)
