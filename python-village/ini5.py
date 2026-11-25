"""
Rosalind INI5 - Working with Files
https://rosalind.info/problems/ini5/

Given: A file containing at most 1000 lines.
Return: A file containing all the even-numbered lines from the original file
        (1-based numbering).
"""

# Input:  data/rosalind_ini5.txt
# Output: data/output_ini5.txt

# Write your solution below.
f = open('data/rosalind_ini5.txt', 'r')
out = open('data/output_ini5.txt', 'w')

numero = 1
for line in f:
    if numero % 2 == 0:
        out.write(line.strip() + '\n')
        print(line.strip())
    numero = numero + 1

f.close()
out.close()
