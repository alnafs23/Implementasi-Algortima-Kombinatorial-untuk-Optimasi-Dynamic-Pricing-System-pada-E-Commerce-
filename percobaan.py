import pandas as pd
import numpy as np
import itertools
import heapq
import time
import matplotlib.pyplot as plt

# 1. Pemrosesan Data
df = pd.read_csv("ecommerce_transactions.csv")
df['Purchase_Amount'] = pd.to_numeric(df['Purchase_Amount'], errors='coerce')
df = df.dropna(subset=['Purchase_Amount'])
df = df[df['Product_Category'].notna()]

# 2. Baseline Revenue
R_baseline = df['Purchase_Amount'].sum()
print(f"Pendapatan Baseline: £{R_baseline:,.0f}")

# 3. Algoritma Kombinatorial
categories = df['Product_Category'].unique()
start_time = time.time()
best_combo, max_revenue = [], 0

for cat in categories:
    subset = df[df['Product_Category'] == cat]
    prices = subset['Purchase_Amount'].sample(min(3, len(subset)), random_state=42).tolist()
    
    for combo in itertools.combinations(prices, 2):
        revenue = sum(combo)
        if revenue > max_revenue:
            max_revenue, best_combo = revenue, combo

execution_time = (time.time() - start_time) * 1000

print(f"Pendapatan Optimal: £{max_revenue:,.0f}")
print(f"Waktu Eksekusi: {execution_time:.2f} ms")
print(f"Kombinasi Harga Terbaik: {best_combo}")

# 4. Simulasi Skalabilitas
sizes = [10000, 25000, 50000, 100000]
revenues = []

for s in sizes:
    subset = df.sample(min(s, len(df)), random_state=42)
    revenues.append(subset['Purchase_Amount'].sample(2, random_state=42).sum())

# 5. Visualisasi
plt.figure(figsize=(7, 4))
plt.plot(sizes, revenues, marker='o', label="Pendapatan Optimal")
plt.title("Gambar 3.1. Peningkatan Pendapatan terhadap Ukuran Dataset")
plt.xlabel("Jumlah Transaksi")
plt.ylabel("Pendapatan Optimal (£)")
plt.legend()
plt.grid(True)
plt.show()
