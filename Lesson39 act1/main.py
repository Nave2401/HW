city = input("Enter the name of the city: ")
temp = float(input("Enter the temperature in Celsius: "))

if temp > 35:
    print ("It's extremely hot today! Make sure to stay hydrated and seek shade when possible.")
elif temp > 25:
    print("It's a good day to go outside and enjoy the weather.")

elif temp > 15:
    print("It's a bit cool today. You might want to wear a light jacket.")

else:
    print("It's quite cold today. Make sure to dress warmly and stay indoors if possible.")
    