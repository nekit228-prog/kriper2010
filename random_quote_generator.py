import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import datetime

# ====== ФАЙЛЫ ДАННЫХ ======
QUOTES_FILE = "quotes.json"
HISTORY_FILE = "history.json"

# ====== НАЧАЛЬНЫЙ СПИСОК ЦИТАТ ======
DEFAULT_QUOTES = [
    {"text": "Будь изменением, которое ты хочешь увидеть в мире.", "author": "Махатма Ганди", "theme": "мотивация"},
    {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "author": "Джон Леннон", "theme": "жизнь"},
    {"text": "Воображение важнее знания.", "author": "Альберт Эйнштейн", "theme": "творчество"},
    {"text": "Ты упускаешь 100% выстрелов, которые не делаешь.", "author": "Уэйн Гретцки", "theme": "мотивация"},
    {"text": "Будь собой; остальные роли уже заняты.", "author": "Оскар Уайльд", "theme": "саморазвитие"},
    {"text": "Сложно победить того, кто никогда не сдаётся.", "author": "Бейб Рут", "theme": "спорт"},
]

# ====== ЗАГРУЗКА / СОХРАНЕНИЕ ЦИТАТ ======
def load_quotes():
    if os.path.exists(QUOTES_FILE):
        with open(QUOTES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        save_quotes(DEFAULT_QUOTES)
        return DEFAULT_QUOTES

def save_quotes(quotes):
    with open(QUOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(quotes, f, ensure_ascii=False, indent=4)

# ====== ЗАГРУЗКА / СОХРАНЕНИЕ ИСТОРИИ ======
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)

# ====== ОСНОВНОЕ ПРИЛОЖЕНИЕ ======
class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("700x600")
        self.root.resizable(False, False)

        self.quotes = load_quotes()
        self.history = load_history()

        # UI элементы
        self.create_widgets()
        self.update_history_listbox()

    def create_widgets(self):
        # Рамка с текущей цитатой
        frame_quote = tk.Frame(self.root, padx=20, pady=20)
        frame_quote.pack(fill=tk.X)

        self.lbl_quote = tk.Label(frame_quote, text="Нажмите кнопку, чтобы получить цитату", font=("Arial", 12, "italic"), wraplength=650, justify=tk.CENTER)
        self.lbl_quote.pack()

        self.lbl_author = tk.Label(frame_quote, text="", font=("Arial", 10, "bold"))
        self.lbl_author.pack()

        btn_generate = tk.Button(frame_quote, text="✨ Сгенерировать цитату", command=self.generate_quote, bg="#4CAF50", fg="white", font=("Arial", 11))
        btn_generate.pack(pady=10)

        # Фильтры
        frame_filters = tk.LabelFrame(self.root, text="Фильтрация истории", padx=10, pady=10)
        frame_filters.pack(fill=tk.X, padx=20, pady=5)

        tk.Label(frame_filters, text="Автор:").grid(row=0, column=0, sticky=tk.W)
        self.author_filter = tk.Entry(frame_filters, width=25)
        self.author_filter.grid(row=0, column=1, padx=5)

        tk.Label(frame_filters, text="Тема:").grid(row=0, column=2, sticky=tk.W)
        self.theme_filter = tk.Entry(frame_filters, width=25)
        self.theme_filter.grid(row=0, column=3, padx=5)

        btn_filter = tk.Button(frame_filters, text="Применить фильтр", command=self.filter_history)
        btn_filter.grid(row=0, column=4, padx=10)

        btn_reset_filter = tk.Button(frame_filters, text="Сбросить", command=self.reset_filter)
        btn_reset_filter.grid(row=0, column=5)

        # История
        frame_history = tk.LabelFrame(self.root, text="История цитат", padx=10, pady=10)
        frame_history.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.history_listbox = tk.Listbox(frame_history, height=15, font=("Arial", 9))
        self.history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(frame_history, command=self.history_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.history_listbox.config(yscrollcommand=scrollbar.set)

        # Кнопка добавления новой цитаты
        btn_add = tk.Button(self.root, text="➕ Добавить новую цитату", command=self.add_quote_dialog, bg="#2196F3", fg="white")
        btn_add.pack(pady=5)

    def generate_quote(self):
        if not self.quotes:
            messagebox.showwarning("Нет цитат", "Добавьте хотя бы одну цитату.")
            return

        quote = random.choice(self.quotes)
        self.lbl_quote.config(text=f"«{quote['text']}»")
        self.lbl_author.config(text=f"— {quote['author']} (тема: {quote['theme']})")

        # Добавляем в историю с меткой времени
        entry = {
            "text": quote["text"],
            "author": quote["author"],
            "theme": quote["theme"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.history.append(entry)
        save_history(self.history)
        self.update_history_listbox()

    def update_history_listbox(self, filtered_history=None):
        self.history_listbox.delete(0, tk.END)
        history_to_show = filtered_history if filtered_history is not None else self.history
        for entry in reversed(history_to_show):  # последние сверху
            self.history_listbox.insert(tk.END, f"[{entry['timestamp']}] {entry['author']}: {entry['text'][:60]}... (т: {entry['theme']})")

    def filter_history(self):
        author = self.author_filter.get().strip().lower()
        theme = self.theme_filter.get().strip().lower()

        if not author and not theme:
            messagebox.showinfo("Фильтр", "Введите автора или тему для фильтрации")
            return

        filtered = []
        for entry in self.history:
            if author and author not in entry["author"].lower():
                continue
            if theme and theme not in entry["theme"].lower():
                continue
            filtered.append(entry)

        if not filtered:
            messagebox.showinfo("Фильтр", "Нет цитат, соответствующих фильтрам")
        self.update_history_listbox(filtered)

    def reset_filter(self):
        self.author_filter.delete(0, tk.END)
        self.theme_filter.delete(0, tk.END)
        self.update_history_listbox()

    def add_quote_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Добавить цитату")
        dialog.geometry("400x300")
        dialog.grab_set()

        tk.Label(dialog, text="Текст цитаты:").pack(pady=(10, 0))
        txt_text = tk.Text(dialog, height=5, width=50)
        txt_text.pack(pady=5)

        tk.Label(dialog, text="Автор:").pack()
        entry_author = tk.Entry(dialog, width=50)
        entry_author.pack(pady=5)

        tk.Label(dialog, text="Тема:").pack()
        entry_theme = tk.Entry(dialog, width=50)
        entry_theme.pack(pady=5)

        def save_new_quote():
            quote_text = txt_text.get("1.0", tk.END).strip()
            author = entry_author.get().strip()
            theme = entry_theme.get().strip()

            if not quote_text or not author or not theme:
                messagebox.showerror("Ошибка", "Все поля обязательны!")
                return

            new_quote = {"text": quote_text, "author": author, "theme": theme}
            self.quotes.append(new_quote)
            save_quotes(self.quotes)
            messagebox.showinfo("Успех", "Цитата добавлена!")
            dialog.destroy()

        tk.Button(dialog, text="Сохранить", command=save_new_quote, bg="green", fg="white").pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteApp(root)
    root.mainloop()