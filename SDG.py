

# Electricity price rate 
KSH_PER_KWH = 25

total_kwh = 0
total_daily_cost = 0
#The user enters an appliance name 
appliance_name = input("Enter appliance name (or q to quit): ").strip()
#The while loop will enable the user to input many appliances
#The program will keep running until the user presses q to quit
while appliance_name.lower() != "q":
#The user can get the power rating by looking for a sticker on the appliance that has the wattage printed. 
#For example, the sticker on the back of a TV.
    power_rating = float(input("Enter power rating (Watts): "))

    # Convert watts to kilowatts in order to calculate the energy consumption.
    power_kw = power_rating / 1000
#The user then enters the hours used per day for example the tv can run for 8 hours
    hours = float(input("Hours used per day: "))

    # The program then calculates the total amount of electricity used over a period of time
    #in kilowatt hours
    kwh = power_kw * hours

    # The program will then calculate the daily cost by multiplying hours used per day with kilowatt hours.
    daily_cost = kwh * KSH_PER_KWH
# The program will then display the name of the appliance, the daily energy it consumes and the daily cost.
    print(f"\n{appliance_name}")
    print(f"Daily Energy Used: {kwh:.2f} kWh")
    print(f"Daily Cost: KSh {daily_cost:.2f}\n")
#The program then adds the kilowatts and daily cost to the total kilowatts and total daily cost of all listed appliances.
    total_kwh += kwh
    total_daily_cost += daily_cost
#As long as the user has not entered q the program asks for another appliance.
    appliance_name = input("Enter another appliance (or q to quit): ").strip()

#The program will then calculate the monthly kilowatt hour and cost.
monthly_kwh = total_kwh * 30
monthly_cost = total_daily_cost * 30
#Finally the program will display the total energy and cost both daily and monthly.
print("\n========== ENERGY SUMMARY ==========")
print(f"Total Daily Energy: {total_kwh:.2f} kWh")
print(f"Estimated Monthly Energy: {monthly_kwh:.2f} kWh")
print(f"Estimated Daily Cost: KSh {total_daily_cost:.2f}")
print(f"Estimated Monthly Cost: KSh {monthly_cost:.2f}")
print("====================================")
print("Thank you for using the Household Energy Calculator!")
   
    

   




