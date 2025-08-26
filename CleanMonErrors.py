import csv
from bs4 import BeautifulSoup
from tkinter import Tk, filedialog, messagebox

# Функция чтения номеров строк из HTML-файла
def get_row_numbers_from_html_xls(file_path):
    try:
        with open(file_path, 'r', encoding='windows-1251') as file:
            content = file.read()
            soup = BeautifulSoup(content, 'html.parser')

            # Ищем таблицы в HTML
            table = soup.find('table')
            rows = table.find_all('tr')

            row_numbers = []
            for row in rows:
                cells = row.find_all('td')
                if cells:
                    cell_value = cells[0].get_text(strip=True)
                    # Проверяем, что в ячейке только цифры
                    if cell_value.isdigit():
                        row_numbers.append(int(cell_value))

            return row_numbers
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка чтения HTML-файла: {e}")
        return []

# Функция удаления строк из .csv
def delete_rows_from_csv(input_csv, output_csv, rows_to_delete):
    try:
        with open(input_csv, 'r', encoding='windows-1251') as csv_in, \
             open(output_csv, 'w', encoding='windows-1251', newline='') as csv_out:
            reader = csv.reader(csv_in, delimiter=';')
            writer = csv.writer(csv_out, delimiter=';')

            for i, row in enumerate(reader, start=1):
                if i not in rows_to_delete:
                    writer.writerow(row)

        messagebox.showinfo("Успех", f"Готово! Результат сохранён в: {output_csv}")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка при обработке .csv файла: {e}")

# Основной сценарий
def main():
    print("Программа для удаления ошибок из файла Мониторинга")
    Tk().withdraw()  # Скрыть главное окно Tkinter

    # Выбор файла XLS
    xls_path = filedialog.askopenfilename(
        title="Выберите XLS файл с ошибками Мониторинга",
        filetypes=[("XLS файлы", "*.xls"), ("Все файлы", "*.*")]
    )
    if not xls_path:
        return

    # Выбор файла CSV
    csv_path = filedialog.askopenfilename(
        title="Выберите CSV файл Мониторинга",
        filetypes=[("CSV файлы", "*.csv"), ("Все файлы", "*.*")]
    )
    if not csv_path:
        return

    # Выбор имени и пути для выходного CSV
    output_csv_name = filedialog.asksaveasfilename(
        title="Введите имя CSV файла для записи результата (без ошибок)",
        defaultextension=".csv",
        filetypes=[("CSV файлы", "*.csv"), ("Все файлы", "*.*")]
    )
    if not output_csv_name:
        return

    # Чтение номеров строк и обработка
    row_numbers = get_row_numbers_from_html_xls(xls_path)
    if row_numbers:
        delete_rows_from_csv(csv_path, output_csv_name, row_numbers)
    else:
        messagebox.showerror("Ошибка", "Не удалось получить номера строк для удаления.")

if __name__ == "__main__":
    main()
