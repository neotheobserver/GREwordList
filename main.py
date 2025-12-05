import sys
import json
import os
from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *

from word_list import List1, List2, List3, List4, List5, List6, List7, List8
from word_list import List9, List10, List11, List12, List13, List14

ALL_LISTS = {
    "List 1": List1, "List 2": List2, "List 3": List3, "List 4": List4,
    "List 5": List5, "List 6": List6, "List 7": List7, "List 8": List8,
    "List 9": List9, "List 10": List10, "List 11": List11,
    "List 12": List12, "List 13": List13, "List 14": List14,
}

RATINGS_FILE = "ratings.json"
if os.path.exists(RATINGS_FILE):
    with open(RATINGS_FILE, "r") as f:
        RATINGS = json.load(f)
else:
    RATINGS = {}

def save_ratings():
    with open(RATINGS_FILE, "w") as f:
        json.dump(RATINGS, f, indent=2)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GRE Vocab")
        self.setMinimumSize(360, 640)
        self.resize(400, 750)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QStackedLayout(central) 

        self.content = QWidget()
        content_layout = QVBoxLayout(self.content)

        title_bar = QWidget()
        title_bar.setFixedHeight(70)
        title_bar.setStyleSheet("background-color: #1E1E1E;")
        tb_layout = QHBoxLayout(title_bar)
        tb_layout.setContentsMargins(15, 0, 15, 0)

        self.menu_btn = QPushButton()
        self.menu_btn.setIcon(self.style().standardIcon(QStyle.SP_TitleBarMenuButton))
        self.menu_btn.setFixedSize(50, 50)
        self.menu_btn.setStyleSheet("background: transparent;")
        self.menu_btn.clicked.connect(self.toggle_drawer)
        tb_layout.addWidget(self.menu_btn)

        self.title_label = QLabel("Learn Vocab")
        self.title_label.setStyleSheet("font-size: 20px; color: white;")
        tb_layout.addWidget(self.title_label, 1)
        content_layout.addWidget(title_bar)

        self.stack = QStackedWidget()
        content_layout.addWidget(self.stack, 1)

        self.drawer = QWidget()
        self.drawer.setStyleSheet("background-color: #1E1E1E;")
        drawer_layout = QVBoxLayout(self.drawer)

        header = QLabel("GRE")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("color: #00D4FF; font-size: 24px; font-weight: bold; padding: 30px;")
        drawer_layout.addWidget(header)

        for text, color, func in [
            ("Learn Vocab", "#1E88E5", self.show_learn),
            ("Search Word", "#43A047", self.show_search),
            ("Revise", "#FB8C00", self.show_revise),
        ]:
            btn = QPushButton(text)
            btn.setStyleSheet(f"background: {color}; color: white; padding: 20px; text-align: left; font-size: 18px; border: none;")
            btn.clicked.connect(func)
            drawer_layout.addWidget(btn)
        drawer_layout.addStretch()

        layout.addWidget(self.content)
        layout.addWidget(self.drawer)
        layout.setCurrentWidget(self.content)

        self.learn_screen = self.create_learn_screen()
        self.search_screen = self.create_search_screen()
        self.revise_screen = self.create_revise_screen()

        self.stack.addWidget(self.learn_screen)
        self.stack.addWidget(self.search_screen)
        self.stack.addWidget(self.revise_screen)

        self.show_learn()

    def toggle_drawer(self):
        if layout := self.centralWidget().layout():
            if layout.currentWidget() is self.drawer:
                layout.setCurrentWidget(self.content)
                self.content.setEnabled(True)
            else:
                layout.setCurrentWidget(self.drawer)
                self.content.setEnabled(False)  

    def show_learn(self):
        self.stack.setCurrentWidget(self.learn_screen)
        self.title_label.setText("Learn Vocab")
        self.toggle_drawer()

    def show_search(self):
        self.stack.setCurrentWidget(self.search_screen)
        self.title_label.setText("Search Word")
        self.toggle_drawer()

    def show_revise(self):
        self.stack.setCurrentWidget(self.revise_screen)
        self.title_label.setText("Revise")
        self.toggle_drawer()

    def create_learn_screen(self):
        w = QWidget()
        l = QVBoxLayout(w)
        l.setContentsMargins(20, 20, 20, 20)
        l.setSpacing(20)

        l.addWidget(QLabel("Select List:"))
        combo1 = QComboBox()
        combo1.addItems(ALL_LISTS.keys())
        combo1.setStyleSheet("padding: 16px; font-size: 18px; background: #1E1E1E; color: white; border-radius: 12px;")
        combo1.currentTextChanged.connect(lambda t: self.on_list_change(t, combo2, display))
        l.addWidget(combo1)

        l.addWidget(QLabel("Select Group:"))
        combo2 = QComboBox()
        combo2.setStyleSheet("padding: 16px; font-size: 18px; background: #1E1E1E; color: white; border-radius: 12px;")
        combo2.currentTextChanged.connect(lambda t: self.show_words(t, combo1.currentText(), display))
        l.addWidget(combo2)

        display = QTextEdit()
        display.setReadOnly(True)
        display.setStyleSheet("background: #1E1E1E; color: white; padding: 16px; font-size: 16px; border-radius: 12px;")
        l.addWidget(display, 1)

        rate_layout = QHBoxLayout()
        for level, color in [("Easy", "#4CAF50"), ("Medium", "#FF9800"), ("Hard", "#F44336")]:
            btn = QPushButton(level)
            btn.setStyleSheet(f"background: {color}; color: white; padding: 16px; font-weight: bold; border-radius: 12px;")
            btn.clicked.connect(lambda _, l=level.lower(): self.rate_group(combo1.currentText(), combo2.currentText(), l, display))
            rate_layout.addWidget(btn)
        l.addLayout(rate_layout)

        combo1.setCurrentIndex(0)
        return w

    def on_list_change(self, list_name, group_combo, display):
        group_combo.clear()
        group_combo.addItems(ALL_LISTS[list_name].keys())
        display.clear()

    def show_words(self, group_name, list_name, display):
        if not group_name or not list_name: return
        words = ALL_LISTS[list_name][group_name]
        display.setPlainText("\n".join(words))
        key = f"{list_name}__{group_name}"
        rating = RATINGS.get(key, "")
        if rating:
            display.append(f"\n\nAlready rated: {rating.upper()}")

    def rate_group(self, list_name, group_name, level, display):
        if not group_name: return
        key = f"{list_name}__{group_name}"
        RATINGS[key] = level
        save_ratings()
        self.show_words(group_name, list_name, display)

    def create_search_screen(self):
        w = QWidget()
        l = QVBoxLayout(w)
        l.setContentsMargins(20, 20, 20, 20)
        l.setSpacing(20)

        l.addWidget(QLabel("Search Word:"))
        search_input = QLineEdit()
        search_input.setPlaceholderText("Type word...")
        search_input.setStyleSheet("padding: 18px; font-size: 18px; background: #1E1E1E; color: white; border-radius: 12px;")
        search_input.textChanged.connect(lambda t: self.do_search(t, result_combo, display))
        l.addWidget(search_input)

        result_combo = QComboBox()
        result_combo.setStyleSheet("padding: 16px; font-size: 18px; background: #1E1E1E; color: white; border-radius: 12px;")
        result_combo.currentTextChanged.connect(lambda t: self.show_search_result(t, display) if t else None)
        l.addWidget(result_combo)

        display = QTextEdit()
        display.setReadOnly(True)
        display.setStyleSheet("background: #1E1E1E; color: white; padding: 16px; font-size: 16px; border-radius: 12px;")
        l.addWidget(display, 1)

        self.search_combo = result_combo
        self.search_display = display
        return w

    def do_search(self, text, combo, display):
        combo.clear()
        display.clear()
        query = text.lower()
        if len(query) < 2: return
        for lname, groups in ALL_LISTS.items():
            for gname, words in groups.items():
                if query in gname.lower() or any(query in w.lower() for w in words):
                    combo.addItem(f"{lname} to {gname}")

    def show_search_result(self, text, display):
        if not text: return
        lname, gname = text.split(" to ")
        words = ALL_LISTS[lname][gname]
        display.setPlainText("\n".join(words))

    def create_revise_screen(self):
        w = QWidget()
        l = QVBoxLayout(w)
        l.setContentsMargins(20, 20, 20, 20)
        l.setSpacing(20)

        l.addWidget(QLabel("Select Difficulty:"))
        diff_combo = QComboBox()
        diff_combo.addItems(["Easy", "Medium", "Hard"])
        diff_combo.setStyleSheet("padding: 16px; font-size: 18px; background: #1E1E1E; color: white; border-radius: 12px;")
        diff_combo.currentTextChanged.connect(lambda t: self.load_revision_groups(t.lower(), group_combo, display))
        l.addWidget(diff_combo)

        group_combo = QComboBox()
        group_combo.setStyleSheet("padding: 16px; font-size: 18px; background: #1E1E1E; color: white; border-radius: 12px;")
        group_combo.currentTextChanged.connect(lambda t: self.show_revision_words(t, display) if t and "No groups" not in t else None)
        l.addWidget(group_combo)

        display = QTextEdit()
        display.setReadOnly(True)
        display.setStyleSheet("background: #1E1E1E; color: white; padding: 16px; font-size: 16px; border-radius: 12px;")
        l.addWidget(display, 1)

        self.revision_group_combo = group_combo
        self.revision_display = display
        diff_combo.setCurrentIndex(0)
        return w

    def load_revision_groups(self, level, combo, display):
        combo.clear()
        display.clear()
        groups = []
        for key, rating in RATINGS.items():
            if rating == level:
                lname, gname = key.split("__", 1)
                groups.append((lname, gname))
                combo.addItem(gname)
        if not groups:
            combo.addItem("No groups rated yet")

    def show_revision_words(self, group_name, display):
        if "No groups" in group_name: return
        for key, rating in RATINGS.items():
            lname, gname = key.split("__", 1)
            if gname == group_name:
                words = ALL_LISTS[lname][gname]
                display.setPlainText("\n".join(words))
                break

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())