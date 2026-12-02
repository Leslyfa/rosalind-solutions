"""
Rosalind REVC - Complementing a Strand of DNA
https://rosalind.info/problems/revc/

Given: A DNA string s of length at most 1000 bp.
Return: The reverse complement sc of s.
"""

# Input:  data/rosalind_revc.txt
# Output: data/output_revc.txt

# Write your solution below.
f = open('data/rosalind_revc.txt', 'r')
out = open('data/output_revc.txt', 'w')

s = f.read().strip()        # leer el texto y quitar el \n final
sc = ''
complement = {
    "G": "C",
    "C": "G",
    "T": "A",
    "A": "T"
}

for letter in s[::-1]:
    sc = sc + complement[letter]

print(sc)

out.write(sc + "\n")

f.close()
out.close()
