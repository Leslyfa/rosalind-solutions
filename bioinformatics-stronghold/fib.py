"""
Rosalind FIB - Rabbits and Recurrence Relations
https://rosalind.info/problems/fib/

Given: Positive integers n <= 40 and k <= 5.
Return: The total number of rabbit pairs present after n months,
        if each reproduction-age pair produces k pairs per generation.
        Recurrence: F(n) = F(n-1) + k * F(n-2), F(1) = F(2) = 1
"""

# Input:  data/rosalind_fib.txt
# Output: data/output_fib.txt

# Write your solution below.

f = open('data/rosalind_fib.txt', 'r')
out = open('data/output_fib.txt', 'w')

s = f.read().strip()        # leer el texto y quitar el \n final
partes = s.split(' ')
n = int(partes[0])
k = int(partes[1])

F = [1,1]

for mes in range(3, n+1):
    F.append(F[-1] + k * F[-2])

print(F[-1])
out.write(str(F[-1]) + "\n")

f.close()
out.close()
