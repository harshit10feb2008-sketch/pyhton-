# Name - Harshit sehrawat
# Rollno. - 2501060025
# Course - Programming for Problem Solving using Python
# Program - BCA (AI & DS)

print('''Welcome to this Calorie Tracker!!
You can use this program to track your daily calories.''')

amount = int(input('How many meals do you want to record? '))

meal = []
calorie = []

for i in range(amount):
    meal_name = input('Enter the meal name: ')
    meal.append(meal_name)
    cal_am = int(input('Enter the calories ingested through this meal: '))
    calorie.append(cal_am)

total_meals = len(meal)
total_calorie = sum(calorie)
average_calorie = total_calorie / total_meals

calorie_target = int(input('Enter your calorie target for the day: '))
calorie_difference = total_calorie - calorie_target

if calorie_difference > 0:
    print('\nYOU HAVE EXCEEDED YOUR DAILY CALORIE LIMIT!!!')
else:
    print('''\nAll the calculations were successful!
YOU ARE WITHIN YOUR DAILY CALORIE LIMIT.''')
    
### OUTPUT ###

print('\nMEAL NAME\tCALORIES')
print('-------------------------------')

for i in range(total_meals):
    print(f'{meal[i]:<15}\t{calorie[i]}')

# These must be OUTSIDE the for-loop
print('\nTotal Calories:\t', total_calorie)
print('Average per Meal:\t', f'{average_calorie:.2f}')
