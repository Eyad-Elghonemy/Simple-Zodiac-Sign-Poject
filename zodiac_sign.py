mon = input("You Can Write Month's Number Or Full Name Or abbreviation Such As 'jan'"+"\nWrite The Month :").strip().lower()

day = int(input("Enter The Day :"))

# months = [
# "january", "jan", "february", "feb", "march", "mar",
# "april", "apr", "may", "june", "jun", "july", "jul",
# "august", "aug", "september", "sep", "october", "oct",
# "november", "nov","december", "dec"]



if day in range(1, 20) and (mon == "1" or mon == "january" or mon == "jan"):
 
    print("Your Zodiac Sign is => Capricorn")

elif day in range(20, 32) and (mon == "1" or mon == "january" or mon == "jan"):

    print("Your Zodiac Sign is => Aquarius")

elif day in range(1, 19) and (mon == "2" or mon == "february" or mon == "feb"):

    print("Your Zodiac Sign is => Aquarius")

elif day in range(19, 30) and (mon == "2" or mon == "february" or mon == "feb"):

    print("Your Zodiac Sign is => Pisces")

elif day in range(1, 21) and (mon == "3" or mon == "march" or mon == "mar"):

    print("Your Zodiac Sign is => Pisces")

elif day in range(21, 32) and (mon == "3" or mon == "march" or mon == "mar"):

    print("Your Zodiac Sign is => Aries")

elif day in range(1, 20) and (mon == "4" or mon == "april" or mon == "apr"):

    print("Your Zodiac Sign is => Aries")

elif day in range(20, 31) and (mon == "4" or mon == "april" or mon == "apr"):

    print("Your Zodiac Sign is => Taurus")

elif day in range(1, 21) and (mon == "5" or mon == "may"):

    print("Your Zodiac Sign is => Taurus")

elif day in range(21, 32) and (mon == "5" or mon == "may"):

    print("Your Zodiac Sign is => Gemini")

elif day in range(1, 21) and (mon == "6" or mon == "june" or mon == "jun"):

    print("Your Zodiac Sign is => Gemini")

elif day in range(21, 31) and (mon == "6" or mon == "june" or mon == "jun"):

    print("Your Zodiac Sign is => Cancer")

elif day in range(1, 23) and (mon == "7" or mon == "july" or mon == "jul"):

    print("Your Zodiac Sign is => Cancer")

elif day in range(23, 32) and (mon == "7" or mon == "july" or mon == "jul"):

    print("Your Zodiac Sign is => Leo")

elif day in range(1, 23) and (mon == "8" or mon == "august" or mon == "aug"):

    print("Your Zodiac Sign is => Leo")

elif day in range(23, 32) and (mon == "8" or mon == "august" or mon == "aug"):

    print("Your Zodiac Sign is => Virgo")

elif day in range(1, 23) and (mon == "9" or mon == "september" or mon == "sep"):

    print("Your Zodiac Sign is => Virgo")

elif day in range(23, 31) and (mon == "9" or mon == "september" or mon == "sep"):

    print("Your Zodiac Sign is => Libra")

elif day in range(1, 23) and (mon == "10" or mon == "october" or mon == "oct"):

    print("Your Zodiac Sign is => Libra")

elif day in range(23, 32) and (mon == "10" or mon == "october" or mon == "oct"):


    print("Your Zodiac Sign is => Scorpio")

elif day in range(1, 22) and (mon == "11" or mon == "november" or mon == "nov"):

    print("Your Zodiac Sign is => Scorpio")

elif day in range(22, 31) and (mon == "11" or mon == "november" or mon == "nov"):

    print("Your Zodiac Sign is => Sagittarius")

elif day in range(1, 22) and (mon == "12" or mon == "december" or mon == "dec"):

    print("Your Zodiac Sign is => Sagittarius")

elif day in range(22, 32) and (mon == "12" or mon == "december" or mon == "dec"):

    print("Your Zodiac Sign is => Capricorn")

else:
    print("Invalid input. Please try again.")
