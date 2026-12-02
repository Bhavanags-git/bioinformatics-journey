codon_table={"CCU":"Pro",
             "AGU":"Ser", "AGC":"Ser",
             "GAU":"Asp",
             "GGU":"Gly",
             "UAA": "Stop", "UAG": "Stop", "UGA": "Stop"}
original="AGU"
Mutated="CCU"
a1=codon_table[original]
a2=codon_table[Mutated]
print(a1,"->",a2)
print(codon_table["GGU"])
#categorising the mutation type
if a1==a2:
  print("silent mutation")
elif a2=="Stop":
  print("nonsense mutation")
else:
  print("missense mutation")
  
