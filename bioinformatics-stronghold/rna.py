"""
Rosalind RNA - Transcribing DNA into RNA
https://rosalind.info/problems/rna/

Given: A DNA string t having length at most 1000 nt.
Return: The transcribed RNA string of t (every 'T' replaced by 'U').
"""

# Input:  data/rosalind_rna.txt
# Output: data/output_rna.txt

# Write your solution below.

f = open('data/rosalind_rna.txt', 'r')
out = open('data/output_rna.txt', 'w')

t = f.read().strip()        # leer el texto y quitar el \n final

rna = ''
for letter in t:
    if letter == "T":
        rna = rna + "U"
    else:
        rna = rna + letter

print(rna)
out.write(rna + '\n')

f.close()                           # 4. cerrar los dos archivos
out.close()
