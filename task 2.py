from datetime import datetime # Імпортуємо модуль datetime
now = datetime.now() # Отримуємо поточну дату та час

print(now.replace(microsecond=0))  # Виводимо поточну дату та час без мікросекунд