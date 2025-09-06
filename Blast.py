from Bio.Blast import NCBIWWW
fasta_string = open("seq1.fa").read()
result_handle = NCBIWWW.qblast("blastn", "nt", fasta_string)
from Bio.Blast import NCBIXML
blast_record = NCBIXML.read(result_handle)
blast_record_length = len(blast_record.alignments)
print("blast_record_length: ", blast_record_length)
len(blast_record.alignments)
e_value_thresh = 0.1
for alignment in blast_record.alignments:
    for hsp in alignment.hsps:
        if hsp.expect < e_value_thresh:
            print("akignment")
            print("sequence:" , alignment.title)
            print("length: ", alignment.length)
            print("e.value :", hsp.expect)
            print(hsp.query)
            print(hsp.match)
            print(hsp.sbjct)