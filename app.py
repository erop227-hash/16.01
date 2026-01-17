import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import sys


def resource_path(relative_path):
    """ Получает абсолютный путь к ресурсу для работы и в exe """
    try:
        # PyInstaller создает временную папку в _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


class SmartHome:
    def __init__(self, root):
        self.root = root
        self.root.title("Умный дом")
        self.root.geometry("900x550")

        self.devices = [
            ("Эл.замок", "Замок на входной двери", "lock.png"),
            ("Умная лампочка", "Управление освещением", "bulb.png"),
            ("Система отопления", "Контроль температуры", "heating.png"),
            ("Автоматический полив", "Полив растений", "watering.png")
        ]

        self.images = {}
        for device, _, filename in self.devices:
            try:
                # Используем resource_path для получения правильного пути
                img_path = resource_path(os.path.join("icons", filename))
                print(f"Пытаемся загрузить: {img_path}")  # Для отладки

                if os.path.exists(img_path):
                    img = Image.open(img_path).resize((80, 80))
                    self.images[device] = ImageTk.PhotoImage(img)
                else:
                    # Альтернатива: используем абсолютный путь от текущей директории
                    alt_path = os.path.join(os.path.dirname(__file__), "icons", filename)
                    if os.path.exists(alt_path):
                        img = Image.open(alt_path).resize((80, 80))
                        self.images[device] = ImageTk.PhotoImage(img)
                    else:
                        print(f"Файл не найден: {filename}")
                        img = Image.new('RGB', (80, 80), color="gray")
                        self.images[device] = ImageTk.PhotoImage(img)
            except Exception as e:
                print(f"Ошибка при загрузке {filename}: {e}")
                img = Image.new('RGB', (80, 80), color="gray")
                self.images[device] = ImageTk.PhotoImage(img)

        self.create_menu()
        self.create_widgets()

    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Открыть", command=lambda: messagebox.showinfo("Открыть", "Открыть файл"))
        file_menu.add_command(label="Сохранить", command=lambda: messagebox.showinfo("Сохранить", "Сохранить файл"))
        file_menu.add_separator()
        file_menu.add_command(label="Закрыть", command=self.root.quit)
        menubar.add_cascade(label="Файл", menu=file_menu)

        dev_menu = tk.Menu(menubar, tearoff=0)
        for device, _, _ in self.devices:
            dev_menu.add_command(label=device, command=lambda d=device: self.open_device(d))
        menubar.add_cascade(label="Устройства", menu=dev_menu)

        instr_menu = tk.Menu(menubar, tearoff=0)
        for device, _, _ in self.devices:
            instr_menu.add_command(label=device, command=lambda d=device: self.show_instruction(d))
        menubar.add_cascade(label="Инструкция", menu=instr_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="О программе", command=self.about)
        menubar.add_cascade(label="Помощь", menu=help_menu)

        self.root.config(menu=menubar)

    def create_widgets(self):
        left = tk.Frame(self.root, bg="#f0f0f0")
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20, pady=20)
        tk.Label(left, text="Умный дом", font=("Arial", 32, "bold"), bg="#f0f0f0").pack(expand=True)

        right = tk.Frame(self.root)
        right.pack(side=tk.RIGHT, fill=tk.Y, padx=20, pady=20)
        tk.Label(right, text="Устройства", font=("Arial", 16, "bold")).pack(pady=10)

        button_frame = tk.Frame(right)
        button_frame.pack()

        for i, (device, desc, _) in enumerate(self.devices):
            row = i // 2
            col = i % 2
            btn = tk.Button(button_frame, text=device, image=self.images.get(device),
                            compound=tk.TOP, width=140, height=120,
                            command=lambda d=device: self.open_device(d),
                            bg="white", font=("Arial", 10, "bold"))
            btn.grid(row=row, column=col, padx=10, pady=10)
            btn.image = self.images.get(device)

            def make_tooltip(w, t):
                def enter(e):
                    tp = tk.Toplevel()
                    tp.wm_overrideredirect(True)
                    tp.wm_geometry(f"+{w.winfo_rootx() + w.winfo_width() + 5}+{w.winfo_rooty()}")
                    tk.Label(tp, text=t, bg="lightyellow", relief="solid", borderwidth=1, padx=5, pady=5).pack()
                    w.tooltip = tp

                def leave(e):
                    if hasattr(w, 'tooltip'): w.tooltip.destroy()

                w.bind("<Enter>", enter)
                w.bind("<Leave>", leave)

            make_tooltip(btn, desc)

    def open_device(self, device_name):
        win = tk.Toplevel(self.root)
        win.title(device_name)
        win.geometry("600x450")

        tabs = ttk.Notebook(win)
        tabs.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        frame1 = tk.Frame(tabs)
        tabs.add(frame1, text="Изображение")
        try:
            filename = [f for d, _, f in self.devices if d == device_name][0]
            # Используем resource_path для получения правильного пути
            img_path = resource_path(os.path.join("icons", filename))

            if os.path.exists(img_path):
                img = Image.open(img_path).resize((300, 200))
                photo = ImageTk.PhotoImage(img)
                tk.Label(frame1, image=photo).pack(pady=20)
                frame1.image = photo
            else:
                # Альтернативный путь
                alt_path = os.path.join(os.path.dirname(__file__), "icons", filename)
                if os.path.exists(alt_path):
                    img = Image.open(alt_path).resize((300, 200))
                    photo = ImageTk.PhotoImage(img)
                    tk.Label(frame1, image=photo).pack(pady=20)
                    frame1.image = photo
        except Exception as e:
            print(f"Ошибка при загрузке изображения в окне: {e}")
            pass

        frame2 = tk.Frame(tabs)
        tabs.add(frame2, text="Характеристики")

        specs_text = tk.Text(frame2, height=10, width=50)
        specs_text.pack(padx=10, pady=10)

        specs = {
            "Эл.замок": "Электронный замок SmartLock Pro имеет электромеханическую конструкцию, работает от 12V DC или батарей. Поддерживает подключение по Wi-Fi 2.4GHz и Bluetooth. Рабочий диапазон температур: от -20°C до +50°C.",
            "Умная лампочка": "Умная лампочка ColorBulb RGB - светодиодная лампа мощностью 9W с цветовой температурой 1800K-6500K. Поддерживает 16 миллионов цветов, управляется по Wi-Fi через приложение.",
            "Система отопления": "Программируемый термостат ThermoControl мощностью 2000W с точностью контроля ±0.5°C. Поддерживает диапазон температур 5°C-35°C, подключение по Wi-Fi и Zigbee.",
            "Автоматический полив": "Система капельного полива AquaSmart с 6 независимыми зонами. Работает при давлении воды 1-4 bar, питание от 5V USB или батарей. Поддерживает Wi-Fi управление."
        }
        specs_text.insert(tk.END, specs.get(device_name, ""))
        specs_text.config(state=tk.DISABLED)

        frame3 = tk.Frame(tabs)
        tabs.add(frame3, text="Функции")

        func_text = tk.Text(frame3, height=10, width=50)
        func_text.pack(padx=10, pady=10)

        functions = {
            "Эл.замок": "Удаленное открытие/закрытие через приложение. Установка временных меток доступа. Просмотр истории входов. Уведомления о событиях. Открытие по пин-коду.",
            "Умная лампочка": "Включение/выключение через приложение. Регулировка яркости от 0% до 100%. Изменение цвета освещения. Создание сценариев освещения. Расписание работы.",
            "Система отопления": "Управление температурой в доме. Программирование расписания на неделю. Режимы работы: комфорт, экономия, отпуск. Экономия энергии. Уведомления о температуре.",
            "Автоматический полив": "Автоматический полив по расписанию. Контроль влажности почвы. Управление 6 зонами полива. Экономия воды. Ручное управление поливом."
        }
        func_text.insert(tk.END, functions.get(device_name, ""))
        func_text.config(state=tk.DISABLED)

        tk.Button(win, text="Закрыть", command=win.destroy).pack(pady=10)

    def show_instruction(self, device_name):
        instr = {
            "Эл.замок": "1. Установите замок\n2. Подключите питание\n3. Настройте приложение",
            "Умная лампочка": "1. Вкрутите лампочку\n2. Включите свет\n3. Добавьте в приложение",
            "Система отопления": "1. Установите термостат\n2. Подключите к котлу\n3. Настройте температуру",
            "Автоматический полив": "1. Подключите систему\n2. Настройте график\n3. Укажите растения"
        }
        messagebox.showinfo(f"Инструкция: {device_name}", instr.get(device_name, ""))

    def about(self):
        messagebox.showinfo("О программе", "Умный дом v1.0\nПо всем вопросам обращаться: erop227@mail.ru")


if __name__ == "__main__":
    root = tk.Tk()
    app = SmartHome(root)
    root.mainloop()