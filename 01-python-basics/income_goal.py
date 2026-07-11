try:
    monthly_goal = int(input("Какой дополнительный доход вы хотите получать в месяц?: "))
    weekday_hours = int(input("Сколько часов в будний день вы готовы работать?: "))
    weekend_hours = int(input("Сколько часов в каждый выходной вы готовы работать?: "))

except ValueError:
    print("Ошибка: необходимо ввести число.")
    exit()

weekly_hours = weekday_hours * 5 + weekend_hours * 2
monthly_hours = weekly_hours * 4.33

required_hourly_income = monthly_goal / monthly_hours

print("Цель по дополнительному доходу:", monthly_goal, "рублей в месяц")
print("Доступное время в неделю:", weekly_hours, "часов")

print("Доступное время в месяц:", round(monthly_hours, 1), "часов")
print("Необходимый средний доход в час:", round(required_hourly_income), "рублей")