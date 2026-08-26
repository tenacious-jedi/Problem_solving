#Problem Integer to Roman
# 12 Roman numerals are formed by appending the conversions of decimal place values from highest to lowest. Converting a decimal place value into a Roman numeral has the following rules:
#If the value does not start with 4 or 9, select the symbol of the maximal value that can be subtracted from the input, append that symbol to the result, subtract its value, and convert the remainder to a Roman numeral.
#If the value starts with 4 or 9 use the subtractive form representing one symbol subtracted from the following symbol, for example, 4 is 1 (I) less than 5 (V): IV and 9 is 1 (I) less than 10 (X): IX. Only the following subtractive forms are used: 4 (IV), 9 (IX), 40 (XL), 90 (XC), 400 (CD) and 900 (CM).
#Only powers of 10 (I, X, C, M) can be appended consecutively at most 3 times to represent multiples of 10. You cannot append 5 (V), 50 (L), or 500 (D) multiple times. If you need to append a symbol 4 times use the subtractive form.
#Given an integer, convert it to a Roman numeral.
#Approach : Create a hashmap of mapping inegers to roman literals include number 4 and 9, for edge cases. We loop through the list of reverse order of the integers which are keys in the hashmap, chipping at the number toi be converted using the largest possible Roman numeral values first, and appending the roman number thus far to the result string until we loop through the entire values.
#Time complexity: O(1)
#Space complexity : O(1)

def getIntToRoman(num):
    roman_map = {
        1000: "M", 900: "CM",
        500: "D",  400: "CD",
        100: "C",  90: "XC",
        50: "L",   40: "XL",
        10: "X",   9: "IX",
        5: "V",    4: "IV",
        1: "I",
    }
    result = ""
    values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    for val in values:
        while val <= num:
            result += roman_map[val]
            num -= val
    return result

def main():
    print(getIntToRoman(51))

main()
