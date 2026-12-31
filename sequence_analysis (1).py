
import csv
from collections import Counter

input_file = "/content/sequence.fasta"
output_file = "/content/sequence_report.csv"

records = []
header = None
sequence = ""

with open(input_file, "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header is not None:
                records.append((header, sequence))
            header = line[1:]
            sequence = ""
        else:
            sequence += line.upper()

if header is not None:
    records.append((header, sequence))

with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Sequence_ID", "Length", "A", "T", "G", "C",
        "Other_Bases", "GC_Content_Percent"
    ])

    for header, sequence in records:
        counts = Counter(sequence)
        a, t, g, c = (counts[x] for x in "ATGC")
        other = len(sequence) - (a + t + g + c)
        total = a + t + g + c
        gc = round((g + c) / total * 100, 2) if total else 0

        writer.writerow([
            header, len(sequence), a, t, g, c, other, gc
        ])

print("Analysis completed!")
print("CSV report created:", output_file)
