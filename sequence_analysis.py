def analyze_fasta(file_path):

    sequences = {}

    with open(file_path, "r") as file:
        current_header = None

        for line in file:
            line = line.strip()

            if line.startswith(">"):
                current_header = line[1:]
                sequences[current_header] = ""

            elif current_header is not None:
                sequences[current_header] += line.upper()

    results = []

    for header, sequence in sequences.items():

        length = len(sequence)

        a = sequence.count("A")
        t = sequence.count("T")
        g = sequence.count("G")
        c = sequence.count("C")

        gc_content = ((g + c) / length) * 100 if length else 0

        report = f"""
Sequence: {header}
Length: {length}
GC Content: {gc_content:.2f}%
Nucleotide Composition:
A: {a}
T: {t}
G: {g}
C: {c}
"""
        results.append(report)

    return "\n".join(results)


if __name__ == "__main__":

    file_path = input("Enter FASTA file path: ")

    output = analyze_fasta(file_path)

    print(output)

    with open("sequence_report.txt", "w") as file:
        file.write(output)
