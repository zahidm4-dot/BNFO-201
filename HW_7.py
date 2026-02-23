# HW 7 - Mahnoor Zahid 

"""
This program asks the user for a DNA seqeunce and a motif. 
It then prints all starting postions where the motif occurs 
in the sequence, including overlapping occurrences. 
"""

# Get the sequence and the motif from the user 
sequence = input("Input sequence: ")
motif = input("Motif: ")

# Set up a string to store the positions we find
positions = ""

# Loop over every possible starting index where the motif could fit 
for i in range(len(sequence) - len(motif) + 1):
    
    #Take the substring of the sequence the same length as the motif 
    piece = sequence[i:i + len(motif)]
    
    #If the substring matches the motif, record the starting index 
    if piece == motif: 
        if positions == "":
            positions = str(i)
        else:
            positions = positions + ", " + str(i)

# Print results 
if positions == "":
    print("Motif found at positions:") 
else: 
    print("Motif found at positions:", positions)