import re


def evaluate_IR_peak (boundary_1, obtained_wavenumber, boundary_2, description, description_of_peak, element_1, molecular_formula, element_2, strength, intensity, f):

    if ((boundary_1 <= int(obtained_wavenumber) <= boundary_2)
    and (description == description_of_peak)
    and (element_1 in molecular_formula and element_2 in molecular_formula)
    and (strength == intensity)):
        print(f"{obtained_wavenumber} is {}")



def check_wavelength (boundary_1, obtained_wavenumber, boundary_2, functional_group_probability):
    if boundary_1 <= obtained_wavenumber <= boundary_2:
        functional_group_probability += 5
        return functional_group_probability
    return None


def check_description (obtained_description,expected_description_of_peak, functional_group_probability):

    if obtained_description == expected_description_of_peak:
        functional_group_probability += 2
        return functional_group_probability
    return None


def check_strength (obtained_strength, expected_strength, functional_group_probability):

    if obtained_strength == expected_strength:
        functional_group_probability += 2
        return functional_group_probability
    return None

def check_chemical_formula(element_needed, obtained_molecular_formula, functional_group_probability):

    find_element = re.search(f'{element_needed}(\\d+)', obtained_molecular_formula)
    if find_element:
        elemental_subscript = int(find_element.group(1))
        if elemental_subscript > 1:
            functional_group_probability += 4
            return functional_group_probability
    else:
        functional_group_probability -= 1000000000
        return functional_group_probability

wavenumber = input("Wavenumber:")
description = input("Description:")
strength = input("Strength:")
chemical_formula = input("Chemical formula:")





Chem_Libre_Texts = [

##################################################### 4000-3000 cm-1 #####################################################

{"boundary_1": 3584, "boundary_2": 3700, "description": "sharp", "strength": "medium", "element_requirement":["O","H","C"], "functional group": "O-H free"},
{"boundary_1": 3200, "boundary_2": 3550, "description": "broad", "strength": "strong", "element_requirement":["O","H","C"], "functional group": "O-H intermolecular bonded "},
{"boundary_1": 3400, "boundary_2": 3500, "description": "", "strength": "medium", "element_requirement":["N","HH","C"], "functional group": "primary amine"},
{"boundary_1": 3300, "boundary_2": 3400, "description": "", "strength": "medium", "element_requirement":["N","HH","C"], "functional group": "aliphatic primary amine"},
{"boundary_1": 3250, "boundary_2": 3300, "description": "", "strength": "medium", "element_requirement":["N","HH","C"], "functional group": "aliphatic primary amine"},
{"boundary_1": 3310, "boundary_2": 3350, "description": "", "strength": "medium", "element_requirement":["N","H","CC"], "functional group": "secondary amine"},
{"boundary_1": 2500, "boundary_2": 3300, "description": "broad", "strength": "strong", "element_requirement":["C","OO","H"], "functional group": "carboxylic acid"},
{"boundary_1": 2700, "boundary_2": 3200, "description": "broad", "strength": "weak", "element_requirement":["C","O","H"], "functional group": "alcohol intermolecular bonded"},
{"boundary_1": 2800, "boundary_2": 3000, "description": "broad", "strength": "strong", "element_requirement":["N","C","H"], "functional group": "amine salt"},

##################################################### 3000-2500 cm-1 #####################################################

{"boundary_1": 3267, "boundary_2": 3333, "description": "sharp", "strength": "strong", "element_requirement":["CC","H"], "functional group": "alkyne"},
{"boundary_1": 3000, "boundary_2": 3100, "description": "", "strength": "medium", "element_requirement":["CC","H"], "functional group": "alkene"},
{"boundary_1": 3000, "boundary_2": 2840, "description": "", "strength": "medium", "element_requirement":["C","H"], "functional group": "alkane"},
{"boundary_1": 2695, "boundary_2": 2830, "description": "", "strength": "medium", "element_requirement":["C","H","O"], "functional group": "aldehyde"},
{"boundary_1": 2550, "boundary_2": 2600, "description": "", "strength": "weak", "element_requirement":["S","H","C"], "functional group": "thiol"},

##################################################### 2000-2400 cm-1 #####################################################

{"boundary_1": 2349, "boundary_2": 2349, "description": "", "strength": "strong", "element_requirement":["OO","C"], "functional group": "carbon dioxide"},
{"boundary_1": 2250, "boundary_2": 2275, "description": "broad", "strength": "strong", "element_requirement":["O","C","N"], "functional group": "isocyanate"},
{"boundary_1": 2222, "boundary_2": 2260, "description": "", "strength": "weak", "element_requirement":["C","N"], "functional group": "nitrile"},
{"boundary_1": 2190, "boundary_2": 2260, "description": "", "strength": "weak", "element_requirement": ["CC"], "functional group": "alkyne disubstituted"},
{"boundary_1": 2140, "boundary_2": 2175, "description": "", "strength": "strong", "element_requirement": ["C", "N", "S"], "functional group": "thiocyanate"},
{"boundary_1": 2120, "boundary_2": 2160, "description": "", "strength": "strong", "element_requirement": ["NNN"], "functional group": "azide"},
{"boundary_1": 2150, "boundary_2": 2150, "description": "", "strength": "", "element_requirement": ["CC", "O"], "functional group": "ketene"},
{"boundary_1": 2120, "boundary_2": 2145, "description": "", "strength": "strong", "element_requirement": ["NN", "C"], "functional group": "carbodiimide"},
{"boundary_1": 2100, "boundary_2": 2140, "description": "", "strength": "weak", "element_requirement": ["CC"], "functional group": "alkyne monosubstituted"},
{"boundary_1": 1990, "boundary_2": 2140, "description": "", "strength": "strong", "element_requirement": ["N", "S", "C"], "functional group": "isothiocyanate"},
{"boundary_1": 1900, "boundary_2": 2000, "description": "", "strength": "medium", "element_requirement": ["CCC"], "functional group": "allene"},
{"boundary_1": 2000, "boundary_2": 2000, "description": "", "strength": "", "element_requirement": ["CC", "N"], "functional group": "ketenimine"},

##################################################### 2000-1650 cm-1 #####################################################

{"boundary_1": 1650, "boundary_2": 2000, "description": "", "strength": "weak", "element_requirement": ["C", "H"], "functional group": "aromatic compound overtone"},

##################################################### 1870-1540 cm-1 #####################################################

{"boundary_1": 1750, "boundary_2": 1750, "description": "", "strength": "strong", "element_requirement": ["CCCC", "OOO"], "functional group": "anhydride"},
{"boundary_1": 1818, "boundary_2": 1818, "description": "", "strength": "strong", "element_requirement": ["CCCC", "OOOO"], "functional group": "anhydride"},
{"boundary_1": 1785, "boundary_2": 1815, "description": "", "strength": "strong", "element_requirement": ["C", "O"], "functional group": "acid halide"},         #####???
{"boundary_1": 1770, "boundary_2": 1800, "description": "", "strength": "strong", "element_requirement": ["C", "O"], "functional group": "acid halide conjugated"},
{"boundary_1": 1775, "boundary_2": 1775, "description": "", "strength": "strong", "element_requirement": ["CCCC", "OOOO"], "functional group": "anhydride conjugated"},
{"boundary_1": 1720, "boundary_2": 1720, "description": "", "strength": "strong", "element_requirement": ["CCCC", "OOOO"], "functional group": "anhydride conjugated"},
{"boundary_1": 1770, "boundary_2": 1780, "description": "", "strength": "strong", "element_requirement": ["CCC", "OO"], "functional group": "vinyl/phenyl ester"},
{"boundary_1": 1760, "boundary_2": 1760, "description": "", "strength": "strong", "element_requirement": ["CCC", "OO", "H"], "functional group": "carboxylic acid monomer"},
{"boundary_1": 1735, "boundary_2": 1750, "description": "", "strength": "strong", "element_requirement": ["CCC", "OO"], "functional group": "δ-lactone"},
{"boundary_1": 1745, "boundary_2": 1745, "description": "", "strength": "strong", "element_requirement": ["CCC", "O"], "functional group": "cyclopentanone"},
{"boundary_1": 1720, "boundary_2": 1740, "description": "", "strength": "strong", "element_requirement": ["CCC", "O"], "functional group": "aldehyde"},
{"boundary_1": 1715, "boundary_2": 1730, "description": "", "strength": "strong", "element_requirement": ["CCC", "OO"], "functional group": "α,β-unsaturated ester"},   ###????
{"boundary_1": 1705, "boundary_2": 1725, "description": "", "strength": "strong", "element_requirement": ["CCC", "O"], "functional group": "aliphatic ketone"},
{"boundary_1": 1706, "boundary_2": 1720, "description": "", "strength": "strong", "element_requirement": ["C", "OO", "H"], "functional group": "carboxylic acid dimer"},
{"boundary_1": 1680, "boundary_2": 1710, "description": "", "strength": "strong", "element_requirement": ["C", "OO", "H"], "functional group": "carboxylic acid conjugated"},
{"boundary_1": 1685, "boundary_2": 1710, "description": "", "strength": "strong", "element_requirement": ["CCC", "O"], "functional group": "aldehyde conjugated"},
{"boundary_1": 1690, "boundary_2": 1690, "description": "", "strength": "strong", "element_requirement": ["C", "O", "N", "HH"], "functional group": "primary amide"},
{"boundary_1": 1640, "boundary_2": 1690, "description": "", "strength": "strong", "element_requirement": ["CCC", "N"], "functional group": "imine/ oxime"},
{"boundary_1": 1666, "boundary_2": 1685, "description": "", "strength": "strong", "element_requirement": ["CCC", "O"], "functional group": "conjugated ketone"},
{"boundary_1": 1680, "boundary_2": 1680, "description": "", "strength": "strong", "element_requirement": ["CCC", "O", "N", "H"], "functional group": "secondary amide"},
{"boundary_1": 1680, "boundary_2": 1680, "description": "", "strength": "strong", "element_requirement": ["CCCC", "O", "N"], "functional group": "tertiary amide"},
{"boundary_1": 1650, "boundary_2": 1650, "description": "", "strength": "strong", "element_requirement": ["CCCC", "O", "N"], "functional group": "δ-lactam"},

##################################################### 1600-1670 cm-1 #####################################################


{"boundary_1": 1668, "boundary_2": 1678, "description": "", "strength": "weak", "element_requirement": ["CCCC", "O", "N"], "functional group": "δ-lactam"},







]

