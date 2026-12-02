# DNA string analyzer
# Reports length, base counts, GC content, RNA and start codon for a DNA sequence
dna="ATGCCGTAGCTAGGCTA"
print(dna)
# length and base counts
length=len(dna)
print("length:",length)
print("A:",dna.count("A"))
print("T:",dna.count("T"))
print("G:",dna.count("G"))
print("C:",dna.count("C"))
# GC content as a percentage
gc=(dna.count("G")+dna.count("C")) / length *100
print("GC Perc:", round(gc,1),"%")
# convert DNA to RNA
rna=dna.replace("T","U")
print("RNA:",rna)
# check for the start codon
if "ATG" in dna:
  print("ATG found")
else:
  print("no start codon")


dna=input("Enter a DNA Sequence:")
dna=dna.upper()
print(dna)
length=len(dna)
print("length:",length)
print("A:",dna.count("A"))
print("T:",dna.count("T"))
print("G:",dna.count("G"))
print("C:",dna.count("C"))
gc=(dna.count("G")+dna.count("C")) / length *100
print("GC Perc:", round(gc,1),"%")
rna=dna.replace("T","U")
print("RNA:",rna)

if "ATG" in dna:
  print("ATG found",idx)
else:
  print("no start codon")
