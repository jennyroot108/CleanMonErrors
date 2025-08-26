import csv
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import filedialog, messagebox

def get_row_numbers_from_html_xls(file_path):
    try:
        with open(file_path, 'r', encoding='windows-1251') as file:
            soup = BeautifulSoup(file.read(), 'html.parser')
            
        # Используем CSS-селектор для поиска ячеек с цифровым содержимым
        cells = soup.select('td:first-child')
        return [int(cell.text.strip()) for cell in cells if cell.text.strip().isdigit()]
    
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка чтения HTML-файла: {e}")
        return []

def delete_rows_from_csv(input_csv, output_csv, rows_to_delete):
    try:
        with open(input_csv, 'r', encoding='windows-1251') as csv_in, \
             open(output_csv, 'w', encoding='windows-1251', newline='') as csv_out:
            
            reader = csv.reader(csv_in, delimiter=';')
            writer = csv.writer(csv_out, delimiter=';')
            
            # Используем генератор для фильтрации строк
            writer.writerows(
                row for i, row in enumerate(reader, 1)
                if i not in rows_to_delete
            )
            
        messagebox.showinfo("Успех", f"Готово! Результат сохранён в: {output_csv}")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка при обработке .csv файла: {e}")

def main():
    print("Программа для удаления ошибок из файла Мониторинга")
    root = tk.Tk()
    root.withdraw()

    # Создаем список файлов для выбора
    file_paths = [
        ("Выберите XLS файл с ошибками Мониторинга", "*.xls"),
        ("Выберите CSV файл Мониторинга", "*.csv"),
        ("Сохранить результат CSV как", "*.csv")
    ]

    selections = []
    for title, pattern in file_paths:
        path = filedialog.askopenfilename(
            title=title,
            filetypes=[("Файлы", pattern), ("Все файлы", "*.*")]
        ) if "Сохранить" not in title else filedialog.asksaveasfilename(
            title=title,
            defaultextension=".csv",
            filetypes=[("CSV файлы", "*.csv")]
        )
        if not path:
            return
        selections.append(path)

    # Обработка файлов
    if row_numbers := get_row_numbers_from_html_xls(selections[0]):
        delete_rows_from_csv(selections[1], selections[2], row_numbers)
    else:
        messagebox.showerror("Ошибка", "Не удалось получить номера строк для удаления.")

if __name__ == "__main__":
    main()
