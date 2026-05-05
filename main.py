import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import datetime

DATA_FILE = "quotes.json"

class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("700x600")

        # Загрузка данных
        self.quotes = []
        self.history = []

        self.load_data()

        # Создание интерфейса
        self.create_widgets()
        self.update_history_listbox()

    def load_data(self):
        """Загружает цитаты и историю из JSON-файла"""
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.quotes = data.get("quotes", [])
                self.history = data.get("history", [])
        else:
            # Предопределённые цитаты
            self.quotes = [
                {"text": "Будь изменением, которое хочешь видеть в мире.", "author": "Махатма Ганди", "theme": "мотивация"},
                {"text": "Я мыслю, следовательно, существую.", "author": "Рене Декарт", "theme": "философия"},
                {"text": "Единственный способ делать великую работу — любить своё дело.", "author": "Стив Джобс", "theme": "работа"},
                {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "author": "Джон Леннон", "theme": "жизнь"},
                {"text": "Не судите о дне по собранному урожаю, а по семенам, которые вы посадили.", "author": "Роберт Льюис Стивенсон", "theme": "мудрость"},
                {"text": "В двух словах я могу выразить всё, что узнал о жизни: она продолжается.", "author": "Роберт Фрост", "theme": "жизнь"}
            ]
            self.history = []

    def save_data(self):
        """Сохраняет цитаты и историю в JSON"""
        data = {
            "quotes": self.quotes,
            "history": self.history
        }
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def add_to_history(self, quote):
        """Добавляет копию цитаты в историю с временной меткой"""
        entry = {
            "text": quote["text"],
            "author": quote["author"],
            "theme": quote["theme"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.history.append(entry)
        self.save_data()
        self.update_history_listbox()

    def generate_quote(self):
        """Выбирает случайную цитату из основного списка"""
        if not self.quotes:
            messagebox.showwarning("Нет цитат", "Добавьте хотя бы одну цитату перед генерацией.")
            return
        quote = random.choice(self.quotes)
        self.add_to_history(quote)
        self.current_quote_var.set(f"{quote['text']}\n— {quote['author']} (тема: {quote['theme']})")

    def update_history_listbox(self, filter_author=None, filter_theme=None):
        """Обновляет список истории с учётом фильтров"""
        self.history_listbox.delete(0, tk.END)
        filtered = self.history
        if filter_author and filter_author != "Все":
            filtered = [q for q in filtered if q["author"] == filter_author]
        if filter_theme and filter_theme != "Все":
            filtered = [q for q in filtered if q["theme"] == filter_theme]

        for q in filtered:
            display = f"{q['timestamp']} – {q['text'][:50]}... — {q['author']} [{q['theme']}]"
            self.history_listbox.insert(tk.END, display)

    def on_filter_change(self, *args):
        """Вызывается при изменении фильтров"""
        author = self.author_filter_var.get()
        theme = self.theme_filter_var.get()
        self.update_history_listbox(filter_author=author if author != "Все" else None,
                                    filter_theme=theme if theme != "Все" else None)

    def add_new_quote(self):
        """Добавляет новую цитату с полной валидацией"""
        text = self.new_text_entry.get().strip()
        author = self.new_author_entry.get().strip()
        theme = self