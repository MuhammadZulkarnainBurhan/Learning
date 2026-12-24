import numpy as np
import random


vocabsize = 10000
dimensions = 64
embeddings = np.empty((0,64))

print(embeddings.shape)
for rows in range(0,vocabsize,1):
    row = np.empty((0))
    for columns in range(0,dimensions,1):
        column = np.random.randn() * 0.01
        row = np.hstack((row,column))
    embeddings = np.vstack((embeddings,row))
print(embeddings.shape)

np.save('embeddings.npy',embeddings)
