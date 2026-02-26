import scipy.sparse as sp 
import numpy as np 
import time



def load_bow(filepath):
    start = time.monotonic()
    seconds = 20
    print("Loading file") 
    with open(filepath, 'r') as f: 
        N = int(f.readline())
        D = int(f.readline())
        nnz = int(f.readline())

        rows, cols, vals = [], [], []

        for (i, line) in enumerate(f): 
            data = line.strip().split() 
            rows.append(int(data[0]) - 1)
            cols.append(int(data[1]) - 1)
            vals.append(int(data[2]))

            if (i + 1) % 10000000 == 0 or time.monotonic() - start >= seconds:
                print(f"line: {i + 1} ") 
                start = time.monotonic() 
        A = sp.coo_matrix((vals, (rows, cols)), shape=(N, D)).tocsr()

        return A, N, D

            