# main.py
from summarizer import abstractive_summary, extractive_summary, map_reduce_summary, chain_of_density_summary

# Load document
with open("document.txt", "r", encoding="utf-8") as f:
    document = f.read()

print("===== 📘 Abstractive Summary =====")
print(abstractive_summary(document))

print("\n===== 📘 Extractive Summary =====")
print(extractive_summary(document))

print("\n===== 📘 Map-Reduce Summary =====")
print(map_reduce_summary(document))

print("\n===== 📘 Chain-of-Density Summary =====")
print(chain_of_density_summary(document))
