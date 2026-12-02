#Validating raw DNA data
dna=input("enter adna sequence:") .strip() .upper()
print(dna)
#verifying valid bases
print(set(dna))
valid_bases = {"A","T","G","C"}
if set(dna) <= valid_bases:
  print("valid")
else:
  print("invalid")

print(set(dna)-valid_bases)

#Version 2
dna=input("enter adna sequence:")
dna=dna.upper()
print(dna)
#error warning if invalid input
if "U" in dna:
  print("input string is RNA")
valid_bases = {"A","T","G","C"}
if len(dna)==0:
  print("empty string : please enter a sequence")
#understanding the string features
elif not set(dna)<=valid_bases:
  print("invalid sequence")
elif len(dna)%3!=0:
  print("length warning", len(dna),"not multiple of 3")
else:
  print("valid sequence",len(dna)//3 ,"number of codons")


#Version 3
dna=input("enter a dna seq")
dna=dna.upper()
print(dna)
dna.strip()
valid_bases={"A","T","G","C"}
stop_codons={"TAG","TGA","TAA"}

if len(dna)==0:
  print("empty dna seq, please enter a dna sequence")
elif "U" in dna:
  print("This is RNA sequence, please replace the 'U' with 'T'")
elif not set(dna)<=valid_bases:
        valid_count=dna.count("A")+dna.count("T")+dna.count("G")+dna.count("c")
        invalid_count=len(dna)-valid_count
        print("invalid sequences found",set(dna)-valid_bases)
        print("Number of invalid characters:",invalid_count)
elif len(dna)%3 !=0:
        print(len(dna), "is not a multiple of 3")
else:
        print("valid dna sequence",len(dna)//3 , "codons")
#Identifying start and stop codons
        if dna[:3] =="ATG":
          print("start codon found",dna[:3])
        else:
          print("no start codon found")
        if dna[-3:] in stop_codons:
          print("stop codon found",dna[-3:])
        else:
          print("stop codon not found")

#using function
dna="TGGCCAATTAGGGTT"
print(f"dna has {dna.count('T')} T bases")
gc=(dna.count("G")+dna.count("C")) / len(dna)*100
print(f"GC Content:{gc:.1f}%")

#using for loop
#1 total=0
dna="ATGGGCAAATTT"
for base in dna:
  if base=="A":
    total=total+1
print(total)
#2 dna="ATTTGCGGACCATT"
for base in range(0,len(dna),3):
  print(dna[base:base+3])
#3 dna="ATTGGACCATGC"
for position,base in enumerate(dna):
  if base=="A":
    print(position)
#4 sum of items in list using loop
dna=[56,25,36,98,73]
total=0
for item in dna:
  total=total+item
print(total)

#5 complement and reverse compliment using loop
comp={"A":"T", "T":"A","G":"C","C":"G"}
dna="ATGAATGGCCA"
result=""
for base in dna:
  result=result+comp[base]
print(result)
print(result[::-1])

#6 creating list using loop
code=[]
dna="ATTAGCATGGCCA"
for base in range(1,len(dna),3):
  code.append(dna[base:base+3])
print(code)
print(type(code))

#7 Converting dna in rna
dna="ATGGATTTACG"
rna=""
for base in dna:
  if base=="T":
    rna=rna+"U"
  else:
    rna=rna+base
print(rna)






