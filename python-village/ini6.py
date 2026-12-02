"""
Rosalind INI6 - Dictionaries
https://rosalind.info/problems/ini6/

Given: A string s of length at most 10000 letters.
Return: The number of occurrences of each word in s
        (case-sensitive, words separated by spaces).
"""

# Input:  data/rosalind_ini6.txt
# Output: data/output_ini6.txt

# Write your solution below.

f = open('data/rosalind_ini6.txt', 'r')
out = open('data/output_ini6.txt', 'w')

s = f.read().strip()        # leer el texto y quitar el \n final
conteo = {}

for word in s.split(' '):
    if word in conteo:
        conteo[word]= conteo[word]+1
    else:
        conteo[word] = 1

for key, value in conteo.items():

    print(key , value)
    out.write(key + ' ' + str(value) + '\n')

f.close()                           # 4. cerrar los dos archivos
out.close()
