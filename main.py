import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, font
from database import Database
from config import DB_CONFIG

class DotaHandbookApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Справочник по Dota 2")
        self.root.geometry("1100x700")
        self.root.resizable(True, True)
        
        self.root.minsize(900, 600)
        
        self.setup_styles()
        
        try:
            self.db = Database(DB_CONFIG)
        except Exception as e:
            messagebox.showerror("Ошибка подключения", f"Не удалось подключиться к базе данных:\n{str(e)}")
            self.root.destroy()
            return
        
        self.create_widgets()
        self.load_heroes()
    
    def setup_styles(self):
        style = ttk.Style()
        
        self.colors = {
            'bg_dark': '#1a1a2e',
            'bg_medium': '#16213e',
            'bg_light': '#0f3460',
            'accent': '#e94560',
            'accent_hover': '#ff6b81',
            'text': '#eaeaea',
            'text_secondary': '#a8a8a8',
            'success': '#00d9ff',
            'border': '#2d3561',
            'button_bg': '#e94560',
            'button_text': '#ffffff'
        }
        
        self.root.configure(bg=self.colors['bg_dark'])
        
        style.configure('Main.TFrame', background=self.colors['bg_dark'])
        style.configure('Card.TFrame', background=self.colors['bg_medium'], 
                       relief='flat', borderwidth=0)
        style.configure('Search.TFrame', background=self.colors['bg_light'])
        
        style.configure('Title.TLabel', background=self.colors['bg_dark'], 
                       foreground=self.colors['text'], font=('Bahnschrift', 22, 'bold'))
        style.configure('Header.TLabel', background=self.colors['bg_light'], 
                       foreground=self.colors['text'], font=('Bahnschrift', 11, 'bold'))
        style.configure('Normal.TLabel', background=self.colors['bg_medium'], 
                       foreground=self.colors['text'], font=('Bahnschrift', 10))
        style.configure('Info.TLabel', background=self.colors['bg_light'], 
                       foreground=self.colors['text_secondary'], font=('Bahnschrift', 10))
        
        style.configure('Accent.TButton', 
                       background=self.colors['accent'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none',
                       font=('Bahnschrift', 11, 'bold'),
                       padding=(25, 12))
        style.map('Accent.TButton',
                 background=[('active', self.colors['accent_hover'])],
                 foreground=[('active', 'white')])
        
        style.configure('Secondary.TButton', 
                       background=self.colors['bg_light'],
                       foreground=self.colors['text'],
                       borderwidth=0,
                       focuscolor='none',
                       font=('Bahnschrift', 10, 'bold'),
                       padding=(20, 10))
        style.map('Secondary.TButton',
                 background=[('active', self.colors['border'])],
                 foreground=[('active', 'white')])
        
        style.configure('Modern.TEntry', 
                       fieldbackground=self.colors['bg_medium'],
                       background=self.colors['bg_medium'],
                       foreground=self.colors['text'],
                       borderwidth=1,
                       relief='solid',
                       insertcolor=self.colors['text'])
        
        style.configure('Modern.TCombobox',
                       fieldbackground=self.colors['bg_medium'],
                       background=self.colors['bg_medium'],
                       foreground=self.colors['text'],
                       arrowcolor=self.colors['accent'],
                       borderwidth=1,
                       relief='solid')
        
        style.map('Modern.TCombobox',
                 fieldbackground=[('readonly', self.colors['bg_medium'])],
                 selectbackground=[('readonly', self.colors['bg_medium'])],
                 selectforeground=[('readonly', self.colors['text'])])
        
        style.configure('Card.TLabelframe', 
                       background=self.colors['bg_medium'],
                       foreground=self.colors['text'],
                       borderwidth=2,
                       relief='flat',
                       labelmargins=10)
        style.configure('Card.TLabelframe.Label', 
                       background=self.colors['bg_medium'],
                       foreground=self.colors['accent'],
                       font=('Segoe UI', 12, 'bold'))
    
    def create_widgets(self):
        menubar = tk.Menu(self.root, bg=self.colors['bg_medium'], fg=self.colors['text'],
                         activebackground=self.colors['accent'], activeforeground='white',
                         bd=0, relief='flat')
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0, bg=self.colors['bg_medium'], 
                           fg=self.colors['text'], activebackground=self.colors['accent'],
                           activeforeground='white', bd=0)
        menubar.add_cascade(label="📁 Файл", menu=file_menu)
        file_menu.add_command(label="➕ Добавить героя", command=self.add_hero_window)
        file_menu.add_command(label="🔄 Обновить данные", command=self.load_heroes)
        file_menu.add_separator()
        file_menu.add_command(label="❌ Выход", command=self.root.quit)
        
        help_menu = tk.Menu(menubar, tearoff=0, bg=self.colors['bg_medium'], 
                           fg=self.colors['text'], activebackground=self.colors['accent'],
                           activeforeground='white', bd=0)
        menubar.add_cascade(label="❓ Помощь", menu=help_menu)
        help_menu.add_command(label="ℹ️ О программе", command=self.show_about)
        
        main_container = ttk.Frame(self.root, style='Main.TFrame')
        main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=0, pady=0)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        header_frame = ttk.Frame(main_container, style='Main.TFrame')
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=20, pady=(20, 10))
        
        title_label = ttk.Label(header_frame, text="🎮 СПРАВОЧНИК ПО DOTA 2", 
                               font=('Bahnschrift', 24, 'bold'),
                               foreground=self.colors['accent'],
                               background=self.colors['bg_dark'])
        title_label.pack(side=tk.LEFT)
        
        subtitle = ttk.Label(header_frame, text="База знаний о героях", 
                            font=('Bahnschrift', 11),
                            foreground=self.colors['text_secondary'],
                            background=self.colors['bg_dark'])
        subtitle.pack(side=tk.LEFT, padx=(15, 0))
        
        main_frame = ttk.Frame(main_container, style='Main.TFrame')
        main_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=20, pady=(0, 20))
        main_container.columnconfigure(0, weight=1)
        main_container.rowconfigure(1, weight=1)
        
        search_frame = ttk.Frame(main_frame, style='Search.TFrame', padding=15)
        search_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        
        search_main_container = ttk.Frame(search_frame, style='Search.TFrame')
        search_main_container.pack(fill=tk.X, expand=True)
        
        search_icon = ttk.Label(search_main_container, text="🔍", 
                               font=('Segoe UI', 16),
                               background=self.colors['bg_light'],
                               foreground=self.colors['success'])
        search_icon.pack(side=tk.LEFT, padx=(0, 5))
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_heroes)
        search_entry = tk.Entry(search_main_container, 
                               textvariable=self.search_var, 
                               width=35,
                               bg=self.colors['bg_medium'],
                               fg=self.colors['text'],
                               font=('Bahnschrift', 11),
                               bd=1,
                               relief='solid',
                               insertbackground=self.colors['accent'])
        search_entry.pack(side=tk.LEFT, ipady=7, padx=2)
        
        filter_icon = ttk.Label(search_main_container, text="🎯", 
                               font=('Segoe UI', 16),
                               background=self.colors['bg_light'],
                               foreground=self.colors['success'])
        filter_icon.pack(side=tk.LEFT, padx=(25, 5))
        
        self.type_filter = ttk.Combobox(search_main_container, 
                                        values=["Все", "Сила", "Ловкость", "Интеллект"], 
                                        state="readonly", 
                                        width=18,
                                        font=('Bahnschrift', 11))
        self.type_filter.set("Все")
        self.type_filter.pack(side=tk.LEFT, ipady=7, padx=2)
        self.type_filter.bind('<<ComboboxSelected>>', lambda e: self.filter_heroes())
        
        self.type_filter.option_add('*TCombobox*Listbox.background', self.colors['bg_medium'])
        self.type_filter.option_add('*TCombobox*Listbox.foreground', self.colors['text'])
        self.type_filter.option_add('*TCombobox*Listbox.selectBackground', self.colors['accent'])
        self.type_filter.option_add('*TCombobox*Listbox.selectForeground', 'white')
        
        list_frame = ttk.LabelFrame(main_frame, text="📋 СПИСОК ГЕРОЕВ", 
                                   style='Card.TLabelframe', padding=15)
        list_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        list_container = tk.Frame(list_frame, bg=self.colors['bg_medium'])
        list_container.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_container, bg=self.colors['bg_light'], 
                                troughcolor=self.colors['bg_medium'],
                                activebackground=self.colors['accent'],
                                bd=0, width=12)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.hero_listbox = tk.Listbox(list_container, yscrollcommand=scrollbar.set,
                                        bg=self.colors['bg_medium'],
                                        fg=self.colors['text'],
                                        selectbackground=self.colors['accent'],
                                        selectforeground='white',
                                        font=('Bahnschrift', 12),
                                        bd=0,
                                        highlightthickness=0,
                                        activestyle='none',
                                        relief='flat')
        self.hero_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.hero_listbox.yview)
        self.hero_listbox.bind('<<ListboxSelect>>', self.on_hero_select)
        
        info_frame = ttk.LabelFrame(main_frame, text="📖 ИНФОРМАЦИЯ О ГЕРОЕ", 
                                   style='Card.TLabelframe', padding=15)
        info_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.info_text = scrolledtext.ScrolledText(info_frame, wrap=tk.WORD,
                                                     bg=self.colors['bg_medium'],
                                                     fg=self.colors['text'],
                                                     font=('Bahnschrift', 11),
                                                     bd=0,
                                                     relief='flat',
                                                     insertbackground=self.colors['accent'],
                                                     selectbackground=self.colors['accent'],
                                                     selectforeground='white',
                                                     padx=15,
                                                     pady=15)
        self.info_text.pack(fill=tk.BOTH, expand=True)
        self.info_text.config(state=tk.DISABLED)
        
        self.info_text.tag_configure('title', font=('Bahnschrift', 18, 'bold'), 
                                    foreground=self.colors['accent'])
        self.info_text.tag_configure('header', font=('Bahnschrift', 13, 'bold'), 
                                    foreground=self.colors['success'])
        self.info_text.tag_configure('label', font=('Bahnschrift', 11, 'bold'), 
                                    foreground=self.colors['text'])
        self.info_text.tag_configure('value', font=('Bahnschrift', 11), 
                                    foreground=self.colors['text_secondary'])
        
        button_frame = ttk.Frame(main_frame, style='Main.TFrame')
        button_frame.grid(row=2, column=0, columnspan=2, pady=(15, 0))
        
        btn_add = tk.Button(button_frame, text="➕  ДОБАВИТЬ ГЕРОЯ", 
                           command=self.add_hero_window,
                           bg=self.colors['accent'],
                           fg='white',
                           font=('Bahnschrift', 11, 'bold'),
                           bd=0,
                           padx=25,
                           pady=12,
                           activebackground=self.colors['accent_hover'],
                           activeforeground='white',
                           cursor='hand2',
                           relief='flat')
        btn_add.pack(side=tk.LEFT, padx=5)
        
        btn_edit = tk.Button(button_frame, text="✏️  РЕДАКТИРОВАТЬ", 
                            command=self.edit_hero_window,
                            bg=self.colors['bg_light'],
                            fg=self.colors['text'],
                            font=('Bahnschrift', 10, 'bold'),
                            bd=0,
                            padx=20,
                            pady=10,
                            activebackground=self.colors['border'],
                            activeforeground='white',
                            cursor='hand2',
                            relief='flat')
        btn_edit.pack(side=tk.LEFT, padx=5)
        
        btn_delete = tk.Button(button_frame, text="🗑️  УДАЛИТЬ", 
                              command=self.delete_hero,
                              bg=self.colors['bg_light'],
                              fg=self.colors['text'],
                              font=('Bahnschrift', 10, 'bold'),
                              bd=0,
                              padx=20,
                              pady=10,
                              activebackground=self.colors['border'],
                              activeforeground='white',
                              cursor='hand2',
                              relief='flat')
        btn_delete.pack(side=tk.LEFT, padx=5)
        
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.rowconfigure(1, weight=1)
    
    def load_heroes(self):
        self.heroes = self.db.get_all_heroes()
        self.display_heroes(self.heroes)
    
    def display_heroes(self, heroes):
        self.hero_listbox.delete(0, tk.END)
        for hero in heroes:
            self.hero_listbox.insert(tk.END, hero['name'])
    
    def filter_heroes(self, *args):
        search_text = self.search_var.get().lower()
        hero_type = self.type_filter.get()
        
        filtered_heroes = []
        for hero in self.heroes:
            name_match = search_text in hero['name'].lower()
            type_match = hero_type == "Все" or hero['primary_attr'] == hero_type
            
            if name_match and type_match:
                filtered_heroes.append(hero)
        
        self.display_heroes(filtered_heroes)
    
    def on_hero_select(self, event):
        selection = self.hero_listbox.curselection()
        if not selection:
            return
        
        hero_name = self.hero_listbox.get(selection[0])
        hero_data = self.db.get_hero_by_name(hero_name)
        
        if hero_data:
            self.display_hero_info(hero_data)
    
    def display_hero_info(self, hero):
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete(1.0, tk.END)
        
        attr_icons = {
            'Сила': '💪',
            'Ловкость': '⚡',
            'Интеллект': '🧠'
        }
        attr_icon = attr_icons.get(hero['primary_attr'], '⭐')
        
        self.info_text.insert(tk.END, f"\n{hero['name'].upper()}\n", 'title')
        self.info_text.insert(tk.END, f"{attr_icon} {hero['primary_attr']} • {hero['role']}\n\n", 'value')
        
        self.info_text.insert(tk.END, "━" * 60 + "\n\n", 'header')
        
        self.info_text.insert(tk.END, "📊 ХАРАКТЕРИСТИКИ\n\n", 'header')
        
        self.info_text.insert(tk.END, f"💪 Сила: ", 'label')
        self.info_text.insert(tk.END, f"{hero['strength']}\n", 'value')
        
        self.info_text.insert(tk.END, f"⚡ Ловкость: ", 'label')
        self.info_text.insert(tk.END, f"{hero['agility']}\n", 'value')
        
        self.info_text.insert(tk.END, f"🧠 Интеллект: ", 'label')
        self.info_text.insert(tk.END, f"{hero['intelligence']}\n\n", 'value')
        
        self.info_text.insert(tk.END, f"💚 Здоровье: ", 'label')
        self.info_text.insert(tk.END, f"{hero['health']}\n", 'value')
        
        self.info_text.insert(tk.END, f"💙 Мана: ", 'label')
        self.info_text.insert(tk.END, f"{hero['mana']}\n", 'value')
        
        self.info_text.insert(tk.END, f"⚔️ Урон: ", 'label')
        self.info_text.insert(tk.END, f"{hero['attack_damage']}\n", 'value')
        
        self.info_text.insert(tk.END, f"🛡️ Броня: ", 'label')
        self.info_text.insert(tk.END, f"{hero['armor']}\n\n", 'value')
        
        self.info_text.insert(tk.END, "━" * 60 + "\n\n", 'header')
        
        self.info_text.insert(tk.END, "📝 ОПИСАНИЕ\n\n", 'header')
        self.info_text.insert(tk.END, f"{hero['description']}\n\n", 'value')
        
        self.info_text.insert(tk.END, "━" * 60 + "\n\n", 'header')
        
        self.info_text.insert(tk.END, "✨ СПОСОБНОСТИ\n\n", 'header')
        self.info_text.insert(tk.END, f"{hero['abilities']}\n", 'value')
        
        self.info_text.config(state=tk.DISABLED)
    
    def add_hero_window(self):
        self.create_hero_form_window("Добавить героя", None)
    
    def edit_hero_window(self):
        selection = self.hero_listbox.curselection()
        if not selection:
            messagebox.showwarning("Предупреждение", "Выберите героя для редактирования!")
            return
        
        hero_name = self.hero_listbox.get(selection[0])
        hero = self.db.get_hero_by_name(hero_name)
        
        if hero:
            self.create_hero_form_window("Редактировать героя", hero)
    
    def create_hero_form_window(self, title, hero_data=None):
        form_window = tk.Toplevel(self.root)
        form_window.title(title)
        form_window.geometry("600x720")
        form_window.resizable(False, False)
        form_window.configure(bg=self.colors['bg_dark'])
        
        form_window.transient(self.root)
        form_window.grab_set()
        
        canvas = tk.Canvas(form_window, bg=self.colors['bg_dark'], highlightthickness=0)
        scrollbar = tk.Scrollbar(form_window, orient="vertical", command=canvas.yview,
                                bg=self.colors['bg_light'], troughcolor=self.colors['bg_dark'],
                                activebackground=self.colors['accent'], bd=0, width=12)
        scrollable_frame = ttk.Frame(canvas, style='Main.TFrame')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        header = ttk.Frame(scrollable_frame, style='Main.TFrame')
        header.pack(fill=tk.X, padx=30, pady=(20, 10))
        
        icon = "➕" if hero_data is None else "✏️"
        ttk.Label(header, text=f"{icon} {title.upper()}", 
                 font=('Segoe UI', 16, 'bold'),
                 foreground=self.colors['accent'],
                 background=self.colors['bg_dark']).pack()
        
        form_frame = ttk.Frame(scrollable_frame, style='Card.TFrame', padding=30)
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        fields = {}
        
        def create_field(label_text, row, field_name, width=40, is_combobox=False, values=None):
            ttk.Label(form_frame, text=label_text, style='Normal.TLabel').grid(
                row=row, column=0, sticky=tk.W, pady=8, padx=(0, 15))
            
            if is_combobox:
                field = ttk.Combobox(form_frame, values=values, state="readonly", 
                                    width=width-3,
                                    font=('Bahnschrift', 10))
                if hero_data and field_name in hero_data:
                    field.set(hero_data[field_name])
                field.option_add('*TCombobox*Listbox.background', self.colors['bg_medium'])
                field.option_add('*TCombobox*Listbox.foreground', self.colors['text'])
                field.option_add('*TCombobox*Listbox.selectBackground', self.colors['accent'])
                field.option_add('*TCombobox*Listbox.selectForeground', 'white')
            else:
                field = tk.Entry(form_frame, 
                               width=width,
                               bg=self.colors['bg_light'],
                               fg=self.colors['text'],
                               font=('Bahnschrift', 10),
                               bd=1,
                               relief='solid',
                               insertbackground=self.colors['accent'])
                if hero_data and field_name in hero_data:
                    field.insert(0, hero_data[field_name])
            
            field.grid(row=row, column=1, pady=8, ipady=5)
            fields[field_name] = field
        
        create_field("Имя героя:", 0, 'name')
        create_field("Основной атрибут:", 1, 'primary_attr', is_combobox=True, 
                    values=["Сила", "Ловкость", "Интеллект"])
        create_field("Роль:", 2, 'role')
        create_field("Сила:", 3, 'strength', width=40)
        create_field("Ловкость:", 4, 'agility', width=40)
        create_field("Интеллект:", 5, 'intelligence', width=40)
        create_field("Здоровье:", 6, 'health', width=40)
        create_field("Мана:", 7, 'mana', width=40)
        create_field("Урон:", 8, 'attack_damage', width=40)
        create_field("Броня:", 9, 'armor', width=40)
        
        ttk.Label(form_frame, text="Описание:", style='Normal.TLabel').grid(
            row=10, column=0, sticky=tk.NW, pady=8, padx=(0, 15))
        fields['description'] = tk.Text(form_frame, width=30, height=4,
                                       bg=self.colors['bg_light'],
                                       fg=self.colors['text'],
                                       font=('Bahnschrift', 10),
                                       bd=1,
                                       relief='solid',
                                       insertbackground=self.colors['accent'])
        if hero_data and 'description' in hero_data:
            fields['description'].insert(1.0, hero_data['description'])
        fields['description'].grid(row=10, column=1, pady=8)
        
        ttk.Label(form_frame, text="Способности:", style='Normal.TLabel').grid(
            row=11, column=0, sticky=tk.NW, pady=8, padx=(0, 15))
        fields['abilities'] = tk.Text(form_frame, width=30, height=5,
                                     bg=self.colors['bg_light'],
                                     fg=self.colors['text'],
                                     font=('Bahnschrift', 10),
                                     bd=1,
                                     relief='solid',
                                     insertbackground=self.colors['accent'])
        if hero_data and 'abilities' in hero_data:
            fields['abilities'].insert(1.0, hero_data['abilities'])
        fields['abilities'].grid(row=11, column=1, pady=8)
        
        button_frame = ttk.Frame(form_frame, style='Card.TFrame')
        button_frame.grid(row=12, column=0, columnspan=2, pady=(20, 0))
        
        def save_hero():
            data = {
                'name': fields['name'].get(),
                'primary_attr': fields['primary_attr'].get(),
                'role': fields['role'].get(),
                'strength': int(fields['strength'].get() or 0),
                'agility': int(fields['agility'].get() or 0),
                'intelligence': int(fields['intelligence'].get() or 0),
                'health': int(fields['health'].get() or 0),
                'mana': int(fields['mana'].get() or 0),
                'attack_damage': fields['attack_damage'].get(),
                'armor': float(fields['armor'].get() or 0),
                'description': fields['description'].get(1.0, tk.END).strip(),
                'abilities': fields['abilities'].get(1.0, tk.END).strip()
            }
            
            if not data['name']:
                messagebox.showwarning("Предупреждение", "Введите имя героя!")
                return
            
            try:
                if hero_data:  
                    data['id'] = hero_data['id']
                    self.db.update_hero(data)
                    messagebox.showinfo("Успех", "Герой обновлен!")
                else:  
                    self.db.add_hero(data)
                    messagebox.showinfo("Успех", "Герой добавлен!")
                
                self.load_heroes()
                form_window.destroy()
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить героя:\n{str(e)}")
        
        btn_save = tk.Button(button_frame, text="💾  СОХРАНИТЬ", 
                            command=save_hero,
                            bg=self.colors['accent'],
                            fg='white',
                            font=('Bahnschrift', 11, 'bold'),
                            bd=0,
                            padx=25,
                            pady=12,
                            activebackground=self.colors['accent_hover'],
                            activeforeground='white',
                            cursor='hand2',
                            relief='flat')
        btn_save.pack(side=tk.LEFT, padx=5)
        
        btn_cancel = tk.Button(button_frame, text="❌  ОТМЕНА", 
                              command=form_window.destroy,
                              bg=self.colors['bg_light'],
                              fg=self.colors['text'],
                              font=('Bahnschrift', 10, 'bold'),
                              bd=0,
                              padx=20,
                              pady=10,
                              activebackground=self.colors['border'],
                              activeforeground='white',
                              cursor='hand2',
                              relief='flat')
        btn_cancel.pack(side=tk.LEFT, padx=5)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def delete_hero(self):
        selection = self.hero_listbox.curselection()
        if not selection:
            messagebox.showwarning("Предупреждение", "Выберите героя для удаления!")
            return
        
        hero_name = self.hero_listbox.get(selection[0])
        
        if messagebox.askyesno("Подтверждение", f"Удалить героя '{hero_name}'?"):
            hero = self.db.get_hero_by_name(hero_name)
            if hero:
                self.db.delete_hero(hero['id'])
                messagebox.showinfo("Успех", "Герой удален!")
                self.load_heroes()
                self.info_text.config(state=tk.NORMAL)
                self.info_text.delete(1.0, tk.END)
                self.info_text.config(state=tk.DISABLED)
    
    def show_about(self):
        about_window = tk.Toplevel(self.root)
        about_window.title("О программе")
        about_window.geometry("400x300")
        about_window.resizable(False, False)
        about_window.configure(bg=self.colors['bg_medium'])
        
        about_window.transient(self.root)
        about_window.grab_set()
        
        content_frame = ttk.Frame(about_window, style='Card.TFrame', padding=30)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(content_frame, text="🎮", font=('Segoe UI', 48),
                 background=self.colors['bg_medium']).pack(pady=(0, 10))
        
        ttk.Label(content_frame, text="Справочник по Dota 2", 
                 font=('Segoe UI', 16, 'bold'),
                 foreground=self.colors['accent'],
                 background=self.colors['bg_medium']).pack(pady=5)
        
        ttk.Label(content_frame, text="Версия 2.0", 
                 font=('Segoe UI', 10),
                 foreground=self.colors['text_secondary'],
                 background=self.colors['bg_medium']).pack(pady=5)
        
        ttk.Label(content_frame, 
                 text="Приложение для просмотра информации\nо героях Dota 2", 
                 font=('Segoe UI', 10),
                 foreground=self.colors['text'],
                 background=self.colors['bg_medium'],
                 justify=tk.CENTER).pack(pady=15)
        
        ttk.Label(content_frame, text="© 2025", 
                 font=('Segoe UI', 9),
                 foreground=self.colors['text_secondary'],
                 background=self.colors['bg_medium']).pack(pady=(10, 0))
        
        close_btn = tk.Button(content_frame, text="Закрыть", 
                             command=about_window.destroy,
                             bg=self.colors['accent'],
                             fg='white',
                             font=('Bahnschrift', 11, 'bold'),
                             bd=0,
                             padx=40,
                             pady=12,
                             activebackground=self.colors['accent_hover'],
                             activeforeground='white',
                             cursor='hand2',
                             relief='flat')
        close_btn.pack(pady=(20, 0))

def main():
    root = tk.Tk()
    app = DotaHandbookApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
