import tkinter as tk
from PIL import Image, ImageTk
import os
import sys


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Перекресток")
        self.root.geometry("800x600")

        # Определяем путь к изображениям
        if getattr(sys, 'frozen', False):
            # Если запущен как exe
            self.base_dir = sys._MEIPASS
        else:
            # Если запущен как скрипт
            self.base_dir = os.path.dirname(os.path.abspath(__file__))

        self.image_dir = os.path.join(self.base_dir, "image")

        # Проверяем наличие папки с изображениями
        if not os.path.exists(self.image_dir):
            print(f"Предупреждение: Папка {self.image_dir} не найдена!")
            # Создаем папку если ее нет
            os.makedirs(self.image_dir, exist_ok=True)

        # Данные для меню с описаниями
        self.menu_items = {
            "Светофоры": [
                ("Для автомобилей", "traffic_car.jpg",
                 "Светофор для автомобилей имеет три цвета:\nКрасный - стой\nЖелтый - приготовься\nЗеленый - можно ехать"),
                ("Для пешеходов", "traffic_pedestrian.jpg",
                 "Светофор для пешеходов:\nКрасный человечек - стой\nЗеленый человечек - можно идти"),
                ("Реверсивный", "traffic_reversible.jpg",
                 "Реверсивный светофор используется на дорогах\nс изменяющимся направлением движения")
            ],
            "Перекрестки": [
                ("Регулируемый", "cross_regulated.jpg",
                 "Регулируемый перекресток:\nДвижение регулируется светофором\nили регулировщиком"),
                ("Нерегулируемый", "cross_unregulated.jpg",
                 "Нерегулируемый перекресток:\nВодители руководствуются\nправилом правой руки"),
                ("Круговой", "cross_round.jpg",
                 "Круговой перекресток:\nПриоритет у тех,\nкто уже находится на круге"),
                ("Т-образный", "cross_t.jpg",
                 "Т-образный перекресток:\nПерекресток в форме буквы Т")
            ],
            "Знаки": [
                ("Пешеходный переход", "sign_crosswalk.jpg",
                 "Знак 'Пешеходный переход':\nМесто, где пешеходы могут\nпереходить дорогу"),
                ("Дети", "sign_children.jpg",
                 "Знак 'Дети':\nУстанавливается вблизи детских учреждений\nВодитель, будь внимателен!"),
                ("Движение пешеходов запрещено", "sign_no_pedestrians.jpg",
                 "Знак 'Движение пешеходов запрещено':\nПешеходам ходить здесь нельзя!"),
                ("Остановка запрещена", "sign_no_stopping.jpg",
                 "Знак 'Остановка запрещена':\nОстанавливаться здесь нельзя"),
                ("Главная дорога", "sign_main_road.jpg",
                 "Знак 'Главная дорога':\nВы находитесь на главной дороге")
            ]
        }

        self.history = []
        self.current_index = -1

        # Создаем интерфейс
        self.setup_ui()

        # Показываем приветствие
        self.show_item("Добро пожаловать!",
                       "Выберите тему в меню для изучения правил дорожного движения\n\n"
                       "В этой программе вы узнаете:\n"
                       "• Виды светофоров\n"
                       "• Типы перекрестков\n"
                       "• Дорожные знаки",
                       "")

        self.root.mainloop()

    def setup_ui(self):
        # Заголовок
        self.title_label = tk.Label(self.root, text="", font=("Arial", 14, "bold"))
        self.title_label.pack(pady=5)

        # Фрейм для изображения
        image_frame = tk.Frame(self.root)
        image_frame.pack(pady=10, fill=tk.BOTH, expand=True)

        # Изображение с центрированием
        self.image_label = tk.Label(image_frame)
        self.image_label.pack(expand=True)

        # Текстовое описание
        self.desc_label = tk.Label(self.root, text="", font=("Arial", 11),
                                   wraplength=750, justify=tk.CENTER)
        self.desc_label.pack(pady=10)

        # Создаем меню
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # Меню Файл
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Выход", command=self.root.quit)

        # Добавляем меню с категориями
        for category, items in self.menu_items.items():
            menu = tk.Menu(menubar, tearoff=0)
            menubar.add_cascade(label=category, menu=menu)
            for name, img, desc in items:
                menu.add_command(label=name,
                                 command=lambda n=name, i=img, d=desc: self.show_item(n, d, i))

        # Панель навигации
        nav_frame = tk.Frame(self.root)
        nav_frame.pack(pady=10)

        # Кнопки навигации
        self.prev_btn = tk.Button(nav_frame, text="← Назад", width=10,
                                  command=self.prev_item, state=tk.DISABLED)
        self.prev_btn.pack(side=tk.LEFT, padx=5)

        home_btn = tk.Button(nav_frame, text="Домой", width=10,
                             command=lambda: self.show_item(
                                 "Добро пожаловать!",
                                 "Выберите тему в меню для изучения правил дорожного движения",
                                 ""))
        home_btn.pack(side=tk.LEFT, padx=5)

        self.next_btn = tk.Button(nav_frame, text="Вперед →", width=10,
                                  command=self.next_item, state=tk.DISABLED)
        self.next_btn.pack(side=tk.LEFT, padx=5)

    def get_image_path(self, image_name):
        """Получить полный путь к изображению"""
        if not image_name:
            return None
        return os.path.join(self.image_dir, image_name)

    def show_item(self, title, description, image_name):
        # Обновляем историю
        self.current_index += 1
        self.history = self.history[:self.current_index]
        self.history.append((title, description, image_name))

        # Обновляем текст
        self.title_label.config(text=title)
        self.desc_label.config(text=description)

        # Загружаем изображение
        if image_name:
            image_path = self.get_image_path(image_name)
            if os.path.exists(image_path):
                try:
                    img = Image.open(image_path)
                    # Подгоняем размер изображения под окно
                    img.thumbnail((700, 400))
                    photo = ImageTk.PhotoImage(img)

                    self.image_label.config(image=photo)
                    self.image_label.image = photo  # Сохраняем ссылку
                except Exception as e:
                    print(f"Ошибка загрузки изображения {image_path}: {e}")
                    self.show_error_image(title)
            else:
                print(f"Файл не найден: {image_path}")
                self.show_error_image(title)
        else:
            # Если нет изображения (стартовый экран)
            self.image_label.config(image="", text="")

        # Обновляем кнопки навигации
        self.update_navigation()

    def show_error_image(self, title):
        """Показать сообщение об ошибке вместо изображения"""
        self.image_label.config(image="",
                                text=f"Изображение не найдено: {title}",
                                font=("Arial", 12),
                                fg="red")

    def update_navigation(self):
        """Обновить состояние кнопок навигации"""
        self.prev_btn.config(state=tk.NORMAL if self.current_index > 0 else tk.DISABLED)
        self.next_btn.config(state=tk.NORMAL if self.current_index < len(self.history) - 1 else tk.DISABLED)

    def prev_item(self):
        """Перейти к предыдущему элементу"""
        if self.current_index > 0:
            self.current_index -= 1
            title, description, image_name = self.history[self.current_index]
            self.show_from_history(title, description, image_name)

    def next_item(self):
        """Перейти к следующему элементу"""
        if self.current_index < len(self.history) - 1:
            self.current_index += 1
            title, description, image_name = self.history[self.current_index]
            self.show_from_history(title, description, image_name)

    def show_from_history(self, title, description, image_name):
        """Показать элемент из истории"""
        self.title_label.config(text=title)
        self.desc_label.config(text=description)

        if image_name:
            image_path = self.get_image_path(image_name)
            if os.path.exists(image_path):
                img = Image.open(image_path)
                img.thumbnail((700, 400))
                photo = ImageTk.PhotoImage(img)
                self.image_label.config(image=photo)
                self.image_label.image = photo
            else:
                self.show_error_image(title)
        else:
            self.image_label.config(image="", text="")

        self.update_navigation()


if __name__ == "__main__":
    app = App()