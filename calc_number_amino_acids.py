""""
Python program that asks the user for a gene name
and the number of nucleotides in its coding sequence.
It then calculates the number of amino acids in the
resulting protein and its estimated molecular weight.
"""

import sys

# taking in name of the DNA Sequence from the user.
GENE_NAME = input('\nPlease enter a name for the DNA sequence: ')
print('Your sequence name is:', GENE_NAME)

# taking in length of the sequence from the user.
LENGTH_SEQUENCE = int(input('Please enter the length of the sequence: '))

# if input is not divisible by three, it should not report a weight.
if LENGTH_SEQUENCE % 3 != 0:
    print("\n\nError: the DNA sequence is not a multiple of 3", file=sys.stderr)
    sys.exit(1)

# calculate the number of amino acids in the protein and its estimated molecular weight in kilodaltons.
else:
    print('The length of the DNA sequence is: ', float(LENGTH_SEQUENCE))
    LENGTH_PTN = float(LENGTH_SEQUENCE/3)
    print('The length of the decoded protein is: ', LENGTH_PTN)
    AVG_WEIGHT = (0.110 * LENGTH_PTN)
    print('The average weight of the protein sequence is: ', AVG_WEIGHT)
