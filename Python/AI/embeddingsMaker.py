import numpy as np
import tkinter as tk
from tkinter import filedialog
import json
tkinter = tk.Tk()
tkinter.withdraw()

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
embeddings = np.empty((0,dimensions))

for rows in range(0,vocabsize,1):
    row = np.empty((0))
    for columns in range(0,dimensions,1):
        column = np.random.randn() * 0.01
        row = np.hstack((row,column))
    embeddings = np.vstack((embeddings,row))
print(f'Succesful, the embeddings dimensions are: {embeddings.shape}, embeddings length: {len(embeddings)}')
np.save('embeddings.npy',embeddings)
