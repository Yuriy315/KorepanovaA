import tkinter as tk
from tkinter import messagebox, ttk
import random
import json
import os

# --- Данные ---
# Список предопределённых цитат (текст, автор, тема)
QUOTES = [
    {"text": "Секрет успеха — постоянство.", "author": "Наполеон Хилл", "theme": "Успех"},
    {"text": "Верь в себя и все получится.", "author": "Неизвестен", "theme": "Мотивация"},
    {"text": "Единственный способ сделать выдающуюся работу — любить то, чем ты занимаешься.", "author": "Стив Джобс",
     "theme": "Работа"},
    {"text": "Жизнь — это то, что происходит, пока ты строишь другие планы.", "author": "Джон Леннон",
     "theme": "Жизнь"},
    {"text": "Не ошибается только тот, кто ничего не делает.", "author": "Неизвестен", "theme": "Ошибки"},
]

# Путь к файлу истории
HISTORY_FILE = 'quotes.json'


class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        # Загрузка истории из файла или создание пустого списка
        self.history = self.load_history()

        # --- Виджеты ---
        # Текущая цитата
        self.quote_text = tk.StringVar()
        self.quote_author = tk.StringVar()
        self.quote_theme = tk.StringVar()

        tk.Label(root, textvariable=self.quote_text, wraplength=450, font=('Arial', 12)).pack(pady=10)
        tk.Label(root, textvariable=self.quote_author, font=('Arial', 10, 'italic')).pack()
        tk.Label(root, textvariable=self.quote_theme, font=('Arial', 10)).pack()

        # Кнопка генерации
        tk.Button(root, text="Сгенерировать цитату", command=self.generate_quote).pack(pady=15)

        # Фильтры
        filter_frame = tk.Frame(root)
        filter_frame.pack(pady=5)

        tk.Label(filter_frame, text="Фильтр по автору:").grid(row=0, column=0)
        self.filter_author = tk.Entry(filter_frame)
        self.filter_author.grid(row=0, column=1, padx=5)

        tk.Label(filter_frame, text="Фильтр по теме:").grid(row=1, column=0)
        self.filter_theme = tk.Entry(filter_frame)
        self.filter_theme.grid(row=1, column=1, padx=5)

        tk.Button(filter_frame, text="Применить фильтр", command=self.apply_filter).grid(row=2, column=0, columnspan=2,
                                                                                         pady=5)

        # История (Listbox с полосой прокрутки)
        history_frame = tk.Frame(root)
        history_frame.pack(pady=10, fill='both', expand=True)

        scrollbar = tk.Scrollbar(history_frame)
        scrollbar.pack(side='right', fill='y')

        self.history_listbox = tk.Listbox(history_frame, yscrollcommand=scrollbar.set, width=70, height=10)
        self.history_listbox.pack(side='left', fill='both')
        scrollbar.config(command=self.history_listbox.yview)

    def generate_quote(self):
        """Выбирает случайную цитату и отображает её."""
        quote = random.choice(QUOTES)
        self.quote_text.set(quote['text'])
        self.quote_author.set(f"— {quote['author']}")
        self.quote_theme.set(f"Тема: {quote['theme']}")

        self.add_to_history(quote)

    def add_to_history(self, quote):
        """Добавляет цитату в историю и сохраняет её."""
        self.history.append(quote)
        self.save_history()
        self.update_history_display()

    def save_history(self):
        """Сохраняет историю в JSON-файл."""
        with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def load_history(self):
        """Загружает историю из JSON-файла."""
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return []
        return []

    def update_history_display(self):
        """Обновляет виджет Listbox с историей."""
        self.history_listbox.delete(0, tk.END)
        for q in self.history:
            display_text = f"{q['text']} | {q['author']} | {q['theme']}"
            self.history_listbox.insert(tk.END, display_text)

    def apply_filter(self):
        """Применяет фильтры по автору и теме к истории."""
        author_filter = self.filter_author.get().strip()
        theme_filter = self.filter_theme.get().strip()

        filtered_history = self.history.copy()

        if author_filter:
            filtered_history = [q for q in filtered_history if author_filter.lower() in q['author'].lower()]

        if theme_filter:
            filtered_history = [q for q in filtered_history if theme_filter.lower() in q['theme'].lower()]

        # Очистка и заполнение Listbox отфильтрованными данными
        self.history_listbox.delete(0, tk.END)

        if not filtered_history:
            self.history_listbox.insert(tk.END, "(Нет совпадений)")

        for q in filtered_history:
            display_text = f"{q['text']} | {q['author']} | {q['theme']}"
            self.history_listbox.insert(tk.END, display_text)


if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteApp(root)
    app.update_history_display()  # Показать историю при запуске
    root.mainloop()