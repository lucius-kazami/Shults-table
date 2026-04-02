import tkinter as tk
import random
import time


class SchulteTable:
    def __init__(self, root):
        self.root = root
        self.root.title("Таблица Шульте")
        self.root.geometry("550x750")

        self.current_number = 1
        self.start_time = None
        self.game_finished = False

        self.top_frame = tk.Frame(root)
        self.top_frame.pack(pady=10)

        self.status_label = tk.Label(
            self.top_frame,
            text="Найдите: 1",
            font=("Arial", 16)
        )
        self.status_label.pack(side=tk.LEFT, padx=10)

        self.timer_label = tk.Label(
            self.top_frame,
            text="Время: 0.0с",
            font=("Arial", 16)
        )
        self.timer_label.pack(side=tk.LEFT, padx=10)

        self.restart_btn = tk.Button(
            root,
            text="Новая игра",
            command=self.restart,
            font=("Arial", 12)
        )
        self.restart_btn.pack(pady=5)

        self.frame = tk.Frame(root)
        self.frame.pack()

        self.numbers = list(range(1, 50))
        self.buttons = []
        self.create_buttons()

    def create_buttons(self):
        random.shuffle(self.numbers)
        self.buttons = []

        for i in range(7):
            for j in range(7):
                num = self.numbers[i * 7 + j]

                btn = tk.Button(
                    self.frame,
                    text=str(num),
                    font=("Arial", 20),
                    width=4,
                    height=2,
                    command=lambda n=num: self.on_click(n)
                )
                btn.grid(row=i, column=j, padx=2, pady=2)
                self.buttons.append((btn, num))

    def on_click(self, number):
        if self.game_finished:
            return

        if self.start_time is None:
            self.start_time = time.time()
            self.update_timer()

        if number == self.current_number:
            for btn, num in self.buttons:
                if num == number:
                    btn.config(bg="lightgreen", state="disabled")
                    break

            self.current_number += 1

            if self.current_number > 49:
                self.game_finished = True
                elapsed = time.time() - self.start_time
                self.status_label.config(text=f"Победа! Время: {elapsed:.1f}с")
            else:
                self.status_label.config(text=f"Найдите: {self.current_number}")
        else:
            self.status_label.config(
                text=f"Неправильно! Ищите: {self.current_number}"
            )

    def update_timer(self):
        """Обновляет таймер каждые 100мс"""
        if not self.game_finished and self.start_time:
            elapsed = time.time() - self.start_time
            self.timer_label.config(text=f"Время: {elapsed:.1f}с")
            self.root.after(100, self.update_timer)

    def restart(self):
        """Перезапускает игру"""
        self.current_number = 1
        self.start_time = None
        self.game_finished = False
        self.status_label.config(text="Найдите: 1")
        self.timer_label.config(text="Время: 0.0с")

        for widget in self.frame.winfo_children():
            widget.destroy()

        self.create_buttons()


if __name__ == "__main__":
    root = tk.Tk()
    game = SchulteTable(root)
    root.mainloop()