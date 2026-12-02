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
