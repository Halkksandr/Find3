import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime

# Файл для сохранения записей о погоде
DATA_FILE = 'weather_records.json'


class WeatherDiary:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Diary")

        # Поля ввода
        self.date_entry = tk.Entry(root, width=20)
        self.date_entry.pack(pady=10)
        self.date_entry.insert(0, "Дата (YYYY-MM-DD)")

        self.temp_entry = tk.Entry(root, width=20)
        self.temp_entry.pack(pady=10)
        self.temp_entry.insert(0, "Температура (°C)")

        self.desc_entry = tk.Entry(root, width=20)
        self.desc_entry.pack(pady=10)
        self.desc_entry.insert(0, "Описание погоды")

        self.precip_entry = tk.StringVar(value="Нет")
        tk.Radiobutton(root, text="Осадки: Да", variable=self.precip_entry, value="Да").pack()
        tk.Radiobutton(root, text="Осадки: Нет", variable=self.precip_entry, value="Нет").pack()

        # Кнопка добавления записи
        add_button = tk.Button(root, text="Добавить запись", command=self.add_record)
        add_button.pack(pady=10)

        # Кнопка загрузки записей
        load_button = tk.Button(root, text="Загрузить записи", command=self.load_records)
        load_button.pack(pady=10)

        # Поле для отображения записей
        self.records_text = tk.Text(root, height=10, width=50)
        self.records_text.pack(pady=10)

        # Кнопка фильтрации
        filter_button = tk.Button(root, text="Фильтровать", command=self.filter_records)
        filter_button.pack(pady=10)

        # Загрузка существующих записей, если файл существует
        self.records = self.load_weather_data()

    # Функция для добавления записи
    def add_record(self):
        date = self.date_entry.get()
        temp = self.temp_entry.get()
        desc = self.desc_entry.get()
        precip = self.precip_entry.get()

        if not self.validate_input(date, temp, desc):
            return

        record = {
            'date': date,
            'temperature': float(temp),
            'description': desc,
            'precipitation': precip
        }

        self.records.append(record)
        self.save_weather_data()
        self.clear_entries()
        self.show_records()

    # Функция для валидации ввода
    def validate_input(self, date, temp, desc):
        if not self.validate_date(date):
            messagebox.showerror("Ошибка", "Неверный формат даты. Ожидается: YYYY-MM-DD.")
            return False

        try:
            float(temp)
        except ValueError:
            messagebox.showerror("Ошибка", "Температура должна быть числом.")
            return False

        if not desc:
            messagebox.showerror("Ошибка", "Описание не должно быть пустым.")
            return False

        return True

    # Функция для проверки формата даты
    def validate_date(self, date):
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return True
        except ValueError:
            return False

    # Функция для загрузки записей о погоде
    def load_weather_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        return []

    # Функция для сохранения записей о погоде в файл
    def save_weather_data(self):
        with open(DATA_FILE, 'w') as f:
            json.dump(self.records, f)

    # Функция для отображения записей
    def show_records(self):
        self.records_text.delete(1.0, tk.END)
        for record in self.records:
            self.records_text.insert(tk.END,
                                     f"{record['date']}: {record['temperature']}°C, {record['description']}, Осадки: {record['precipitation']}\n")

    # Функция для фильтрации записей
    def filter_records(self):
        filtered_records = [r for r in self.records if r['temperature'] > 10]  # Фильтруем по температуре выше 10°C
        self.records_text.delete(1.0, tk.END)
        for record in filtered_records:
            self.records_text.insert(tk.END,
                                     f"{record['date']}: {record['temperature']}°C, {record['description']}, Осадки: {record['precipitation']}\n")

    # Функция для очистки полей ввода
    def clear_entries(self):
        self.date_entry.delete(0, tk.END)
        self.temp_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        self.precip_entry.set("Нет")


# Создаем главное окно и запускаем приложение
root = tk.Tk()
app = WeatherDiary(root)
root.mainloop()