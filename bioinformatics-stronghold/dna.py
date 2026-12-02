"""
Rosalind DNA - Counting DNA Nucleotides
https://rosalind.info/problems/dna/

Given: A DNA string s of length at most 1000 nt.
Return: Four integers (separated by spaces) counting the number of times
        that the symbols 'A', 'C', 'G', and 'T' occur in s.
"""

# Input:  data/rosalind_dna.txt
# Output: data/output_dna.txt

f = open('data/rosalind_dna.txt', 'r')
out = open('data/output_dna.txt', 'w')

s = f.read().strip()        # leer el texto y quitar el \n final
conteo = {}

for letter in s:
    if letter in conteo:
        conteo[letter]= conteo[letter]+ 1
    else:
        conteo[letter] = 1

resultado = str(conteo['A']) + ' ' + str(conteo['C']) + ' ' + str(conteo['G']) + ' ' + str(conteo['T'])
print(resultado)
out.write(resultado + '\n')



f.close()                           # 4. cerrar los dos archivos
out.close()
