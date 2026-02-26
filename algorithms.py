import numpy as np
import scipy.sparse as sp
import matplotlib.pyplot as plt
import seaborn as sns
from data import load_bow
import os

def multiply(A, N, D, B, L, d): 
    print("Beginning multiplication")
    col_A_norm = sp.linalg.norm(A, axis=0)
    row_B_norm = np.linalg.norm(B, axis=1)
    probs = (col_A_norm * row_B_norm)
    probs = probs / probs.sum() 
    print("probs computed")

    idx = np.random.choice(np.arange(D), L, replace=True, p=probs)

    scales = 1 / (L * probs[idx])  
    cols = A[:, idx]                
    C_approx = cols.multiply(scales).dot(B[idx, :])

    return C_approx

def randomize(D, A, N, L): 
    results = {} 

    for d in [5, 10, 20]: 
        B = np.ones((D, d)) 
        C = A @ B 
        results[d] = (B, C) 
    
        C_approx = multiply(A, N, D, B, L, d)
        results[d] += (C_approx,)
    return results 

def frobenius_error(C, C_approx): 
    return np.linalg.norm(C - C_approx)/np.linalg.norm(C)

def plotting(L):
    output_folder = "graphs"
    file_name = f"plot_multiple.png"
    fig, axes = plt.subplots(nrows=1, ncols=1, figsize=(10, 12))
    A, N, D = load_bow("dataset/data/data.txt")

    for (i, l) in enumerate(L): 
        results = randomize(D, A, N, l)
        y_vals = [] 
        x_vals = [5, 10, 20]
        for result in results.keys(): 
            C = results[result][1]
            C_approx = results[result][2]
            error = frobenius_error(C, C_approx) 
            y_vals.append(error)
        print(f"Plotting graph: {i+1}")
        axes.plot(x_vals, y_vals) 
        axes.set_title(f"Frobenius Error, L = {[l]}")  # Subplot title
        axes.set_xlabel("d")           # X-axis label
        axes.set_ylabel("Error")  
    
    plt.show()
    save_path = os.path.join(output_folder, file_name)
    fig.savefig(save_path, bbox_inches='tight', dpi=300)

    print(f"Plot saved to: {save_path}")

        
        
        

