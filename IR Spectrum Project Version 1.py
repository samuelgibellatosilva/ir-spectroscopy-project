#Randomn stuff I thought I should write from bro code:
# Variable = a reusable container from a value (string = characters/text, integer = whole numbers, float = decimal, boolean = true or false stuff)
#            The variable behaves as if it was the value that it contains
# arithmetic = + addition
#              - substraction
#              * multiplication
#              / division (returns a float)
#              // integer division (returns an integer)
#              % remainder


def evaluate_IR_peak (boundary_1, wavenumber, boundary_2, description, description_of_peak, element_1, molecular_formula, element_2, strength, intensity, functional_group):

    if (boundary_1 <= wavenumber <= boundary_2):
            and description == description_of_peak
            and element_1 in molecular_formula and element_2 in molecular_formula
            and strength == intensity
            print(f"{wavenumber} is {functional_group}")


wavenumber = 2600
description = ""
strength = "weak"
chemical_formula = "C5H7O2N5S4"

evaluate_IR_peak(3584, wavenumber, 3700, description, sharp, O, chemical_formula, H, strength, intensity, O-H stretch alcohol which is free)




# For wavenumber values between 4000-3000cm-1
if (3584 <= wavenumber <= 3700
        and description == "sharp"
        and "O" in chemical_formula and "H" in chemical_formula
        and strength == "medium"):
    print(f"{wavenumber} is O-H stretch alcohol which is free")

elif (3200 <= wavenumber <= 3550
      and description == "broad"
      and "O" in chemical_formula and "H" in chemical_formula
      and strength == "strong"):
    print (f"{wavenumber} is O-H stretch alcohol which is intermolecular bonded")

elif (3400 <= wavenumber <= 3500
      and "N" in chemical_formula and "H" in chemical_formula
      and strength == "medium"):
    print (f"{wavenumber} is N-H stretch primary amine")

elif (3250 <= wavenumber <= 3400
      and "N" in chemical_formula and "H" in chemical_formula
      and strength == "medium"):
    print (f"{wavenumber} is N-H stretch aliphatic primary amine")

elif (3310 <= wavenumber <= 3350
      and "N" in chemical_formula and "H" in chemical_formula
      and strength == "medium"):
    print (f"{wavenumber} is N-H stretch secondary amine")

elif (2500 <= wavenumber <= 3000
      and description == "broad"
      and "O" in chemical_formula and "H" in chemical_formula and "C" in chemical_formula):
    print (f"{wavenumber} is O-H stretch carboxylic acid")

elif (2700 <= wavenumber <= 3200
    and description == "broad"
    and "O" in chemical_formula and "H" in chemical_formula
    and strength == "weak"):
    print (f"{wavenumber} is O-H alcohol stretch with intermolecular bonding")

elif (2800 <= wavenumber <= 3000
      and description == "broad"
      and "N" in chemical_formula and "H" in chemical_formula
      and strength == "strong"):
    print (f"{wavenumber} is N-H amine salt stretch")

# For wavenumbers between 3000-2500cm-1
elif (3267 <= wavenumber <= 3333
      and description == "sharp"
      and "C" in chemical_formula and "H" in chemical_formula
      and strength == "strong"):
    print (f"{wavenumber} is C-H alkyne stretch")

elif (3000 <= wavenumber <= 3100
      and strength == "medium"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H alkene stretch")

elif (2840 <= wavenumber <= 3000
      and strength == "medium"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H alkane stretch")

elif (2695 <= wavenumber <= 2830
      and strength == "medium"
      and "C" in chemical_formula and "H" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is aldehyde C-H stretch")

elif (2550 <= wavenumber <= 2600
      and strength == "weak"
      and "S" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is aldehyde S-H stretch")

elif (wavenumber == 2349
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is O=C=O stretch carbon dioxide")

elif (2250 <= wavenumber <= 2275
      and strength == "strong"
      and description == "broad"
    and "N" in chemical_formula and "O" in chemical_formula and "C" in chemical_formula):
    print(f"{wavenumber} is N=C=O stretch isocyanate")

elif (2222 <= wavenumber <= 2275
      and strength == "weak"
      and "C" in chemical_formula and "N" in chemical_formula):
    print(f"{wavenumber} is N=C stretch nitrile")

elif (2190 <= wavenumber <= 2260
      and strength == "weak"
      and "C" in chemical_formula):
    print(f"{wavenumber} is C-C triple bond alkyne disubstituted stretch")

elif (2140 <= wavenumber <= 2175
      and strength == "strong"
      and "C" in chemical_formula and "S" in chemical_formula and "N" in chemical_formula):
    print(f"{wavenumber} is S-C---N stretch thiocyanate")

elif (2120 <= wavenumber <= 2160
      and strength == "strong"
      and "N" in chemical_formula):
    print(f"{wavenumber} is N=N=N stretch azide")

elif (2120 <= wavenumber <= 2145
      and strength == "strong"
      and "N" in chemical_formula and "C" in chemical_formula):
    print(f"{wavenumber} is N=C=N stretch carbodiimide")

elif (2100 <= wavenumber <= 2140
      and strength == "weak"
      and "C" in chemical_formula):
    print(f"{wavenumber} is C triple bond stretch monosubstituted alkyne")

elif (1990 <= wavenumber <= 2140
      and strength == "strong"
      and "C" in chemical_formula and "S" in chemical_formula and "S" in chemical_formula):
    print(f"{wavenumber} is N=C=S stretch isothiocyanate")

elif (1990 <= wavenumber <= 2000
      and strength == "medium"
      and "C" in chemical_formula):
    print(f"{wavenumber} is C=C=C stretch allene")

# For wavenumbers 2000-1650 cm-1
elif (1650 <= wavenumber <= 2000
      and strength == "weak"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H aromatic bend")

# For wavenumbers 1870-1540 cm-1
elif (wavenumber in (1850, 1750)
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O stretch anhydride")

elif (1750 <= wavenumber <= 1815
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O stretch acid halide")

elif (1770 <= wavenumber <= 1800
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O stretch conjugated acid halide")

elif (wavenumber in (1775, 1720)
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O stretch conjugated anhydride")

elif (1770 <= wavenumber <= 1780
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O vinyl or phenyl ester stretch")

elif (wavenumber == 1760
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is carboxylic acid stretch")

elif (1735 <= wavenumber <= 1750
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is esters 6-membered lactone stretch")

elif (wavenumber == 1745
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O cyclopentanone stretch")

elif (1720 <= wavenumber <= 1740
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O aldehyde stretch")

elif (1705 <= wavenumber <= 1725
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O aliphatic ketone stretch")

elif (1706 <= wavenumber <= 1720
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O carboxylic acid dimer stretch")

elif (1680 <= wavenumber <= 1710
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O conjugated acid stretch")

elif (1685 <= wavenumber <= 1710
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O conjugated aldehyde stretch")

elif (wavenumber == 1690
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula and "N" in chemical_formula):
    print(f"{wavenumber} is C=O primary amide stretch")

elif (1640 <= wavenumber <= 1690
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O imine/oxime stretch")

elif (1666 <= wavenumber <= 1685
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C=O conjugated ketone")

elif (wavenumber == 1680
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula and "N" in chemical_formula):
    print(f"{wavenumber} is C=O tertiary or secondary amide")

# for wavenumbers 1670-1600 cm-1

elif (1668 <= wavenumber <= 1678
      and strength == "weak"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C=C stretch disubstituted trans")

elif (1665 <= wavenumber <= 1675
      and strength == "weak"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C=C stretch trisubstituted")

elif (1655 <= wavenumber <= 1675
      and strength == "weak"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C=C stretch tetrasubstituted")

elif (1626 <= wavenumber <= 1662
      and strength == "medium"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C=C stretch disubstituted cis")

elif (1648 < wavenumber <= 1658
      and strength == "medium"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C=C stretch vinylidene")

elif (1600 <= wavenumber <= 1650
      and strength == "medium"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C=C conjugated alkene stretch")

elif (1580 <= wavenumber <= 1650
      and strength == "medium"
      and "N" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is N-H amine bend")

elif (1566 <= wavenumber <= 1650
      and strength == "medium"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C=C cyclic alkene stretch")

elif (1638 <= wavenumber <= 1648
      and strength == "strong"
      and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C=C alkene stretch monosubstituted")

# For wavenumbers 1600 - 1300cm-1

elif ((1500 <= wavenumber <= 1550
    or 1290 <= wavenumber <= 1372)
    and strength == "strong"
    and "N" in chemical_formula and "O" in chemical_formula):
   print(f"{wavenumber} is N-O stretch")

elif (wavenumber == 1465
     and strength == "medium"
     and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H alkane bend methylene group")

elif ((wavenumber == 1450
     or wavenumber == 1375)
     and strength == "medium"
     and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H alkane methyl group bend")

elif (1380 <= wavenumber <= 1390
     and strength == "medium"
     and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H aldehyde bend")

elif ((1380 <= wavenumber <= 1385
    or 1365 <= wavenumber <= 1370)
    and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H alkane bend")

#For 1400-1000cm-1 wavenumbers

elif (1395 <= wavenumber <= 1440
     and strength == "medium"
     and "O" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is O-H carboxylic acid bend")

elif (1330 <= wavenumber <= 1440
     and strength == "medium"
     and "O" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is O-H alcohol bend")

elif ((1380 <= wavenumber <= 1440
     or 1185 <= wavenumber <= 1200)
     and strength == "strong"
     and "O" in chemical_formula and "S" in chemical_formula):
    print(f"{wavenumber} is S=O sulfate stretch")

elif ((1380 <= wavenumber <= 1410
      or 1177 <= wavenumber <= 1204)
      and strength == "strong"
      and "O" in chemical_formula and "S" in chemical_formula):
    print(f"{wavenumber} is S=O sulfonyl chloride stretch")

elif (1000 <= wavenumber <= 1400
     and strength == "strong"
     and "C" in chemical_formula and "F" in chemical_formula):
    print(f"{wavenumber} is C-F stretch")

elif (1310 <= wavenumber <= 1390
     and strength == "medium"
     and "O" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is phenol O-H bend")

elif ((1335 <= wavenumber <= 1372
     or 1168 <= wavenumber <= 1195)
     and strength == "strong"
     and "S" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is S=O sulfonate stretch")

elif ((1335 <= wavenumber <= 1370
     or 1155 <= wavenumber <= 1170)
    and strength == "strong"
    and "S" in chemical_formula and "O" in chemical_formula and "N" in chemical_formula):
    print(f"{wavenumber} is S=O sulfonamide stretch")

elif (1342 <= wavenumber <= 1350
      and strength == "strong"
      and "S" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is S=O sulfonic acid stretch")

elif ((1300 <= wavenumber <= 1350
      or 1120 <= wavenumber <= 1160)
      and strength == "strong"
      and "S" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is S=O sulfone stretch")

elif (1266 <= wavenumber <= 1342
     and strength == "strong"
     and "C" in chemical_formula and "N" in chemical_formula):
    print(f"{wavenumber} is C-N aromatic amine stretch")

elif (1250 <= wavenumber <= 1310
     and strength == "strong"
     and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C-O aromatic ester stretch")

elif ((1200 <= wavenumber <= 1275
     or 1020 <= wavenumber <= 1075)
     and strength == "strong"
     and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C-O alkyl aryl ether stretch")

elif (1020 <= wavenumber <= 1250
     and strength == "medium"
     and "C" in chemical_formula and "N" in chemical_formula):
    print(f"{wavenumber} is C-N amine stretch")

elif ((1200 <= wavenumber <= 1225
     or 1020 <= wavenumber <= 1075)
     and strength == "strong"
     and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C-O vinyl ester stretch")

elif (1163 <= wavenumber <= 1210
    and strength == "strong"
    and "C" in chemical_formula and "O" in chemical_formula):
   print(f"{wavenumber} is C-O ester stretch")

elif (1124 <= wavenumber <= 1205
    and strength == "strong"
    and "C" in chemical_formula and "O" in chemical_formula):
   print(f"{wavenumber} is C-O tertiary alcohol stretch")

elif (1085 <= wavenumber <= 1150
    and strength == "strong"
    and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C-O aliphatic ether stretch")

elif (1087 <= wavenumber <= 1124
    and strength == "strong"
    and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C-O a secondary alcohol stretch")

elif (1050 <= wavenumber <= 1085
      and strength == "strong"
      and "C" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is C-O a primary alcohol stretch")

elif (1030 <= wavenumber <= 1070
      and strength == "strong"
      and "S" in chemical_formula and "O" in chemical_formula):
    print(f"{wavenumber} is S=O sulfate stretch")

elif (1040 <= wavenumber <= 1050
      and strength == "strong"
      and "O" in chemical_formula and "C" in chemical_formula
      and description == "broad"):
    print(f"{wavenumber} is CO-O-CO anhydride stretch")

elif ((905 <= wavenumber <= 915
     or 985 <= wavenumber <= 995)
     and strength == "strong"
     and "C" in chemical_formula):
    print(f"{wavenumber} is C=C monosubstituted bend")

elif (960 <= wavenumber <= 980
      and strength == "strong"
      and "C" in chemical_formula):
    print(f"{wavenumber} is C=C disubstituted trans bend")

elif (885 <= wavenumber <= 895
      and strength == "strong"
      and "C" in chemical_formula):
    print(f"{wavenumber} is C=C vinylidene bend")

elif (790 <= wavenumber <= 840
      and strength == "medium"
      and "C" in chemical_formula):
    print(f"{wavenumber} is alkene trisubstituted bend")

elif (665 <= wavenumber <= 730
      and strength == "strong"
      and "C" in chemical_formula):
    print(f"{wavenumber} is C=C disubstituted cis bend")

#For wavelength 700-900cm-1

elif ((790 <= wavenumber <= 830
     or 860 <= wavenumber <= 900)
     and strength == "strong"
     and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H bend within 1,2,4-trisubstituted ring")

elif ((860 <= wavenumber <= 900
    or 800 <= wavenumber <= 760)
    and strength == "strong"
    and "C" in chemical_formula and "H" in chemical_formula):
   print(f"{wavenumber} is C-H bend within a 1,3-disubstituted ring")

elif (790 <= wavenumber <= 830
    and strength == "strong"
    and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H bend within 1,4 disubstituted ring OR a 1,2,3,4-tetrasubstituted ring")

elif (760 <= wavenumber <= 800
    and strength == "strong"
    and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H bend within a 1,2,3-trisubstituted ring")

elif (735 <= wavenumber <= 775
    and strength == "strong"
     and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H bend within a 1,2-disubstituted ring")

elif ((730 <= wavenumber <= 770
    or 680 <= wavenumber <= 720)
    and strength == "strong"
    and "C" in chemical_formula and "H" in chemical_formula):
    print(f"{wavenumber} is C-H bend monosubstituted benzene ring")

else:
    print("No result found")