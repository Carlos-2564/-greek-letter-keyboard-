# -*- coding: utf-8 -*-
"""希腊字母数学键盘：置顶小窗口，点击字母或数学符号后把字符输入到刚才正在使用的输入框。"""

import ctypes
from ctypes import wintypes
import os
import sys
import tkinter as tk

APP_NAME = "希腊字母数学键盘"


def _resource_path(name):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)

user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

# 单实例
ERROR_ALREADY_EXISTS = 183
kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
_mutex = kernel32.CreateMutexW(None, False, "Local\\GreekLetterKeyboard_Carlos")
if kernel32.GetLastError() == ERROR_ALREADY_EXISTS:
    # 已在运行：把已有窗口提到前面
    hwnd = user32.FindWindowW(None, APP_NAME)
    if not hwnd:
        hwnd = user32.FindWindowW(None, "希腊字母键盘")
    if hwnd:
        user32.ShowWindow(hwnd, 9)  # SW_RESTORE
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0010)
    raise SystemExit(0)

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    try:
        user32.SetProcessDPIAware()
    except Exception:
        pass

GWL_EXSTYLE = -20
WS_EX_NOACTIVATE = 0x08000000
WS_EX_TOOLWINDOW = 0x00000080
WS_EX_TOPMOST = 0x00000008

HWND_TOPMOST = -1
SWP_NOSIZE = 0x0001
SWP_NOMOVE = 0x0002
SWP_NOACTIVATE = 0x0010
SWP_FRAMECHANGED = 0x0020
SWP_SHOWWINDOW = 0x0040

INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004

ULONG_PTR = ctypes.c_size_t

if ctypes.sizeof(ctypes.c_void_p) == 8:
    GetWindowLong = user32.GetWindowLongPtrW
    SetWindowLong = user32.SetWindowLongPtrW
    GetWindowLong.restype = ctypes.c_ssize_t
    SetWindowLong.restype = ctypes.c_ssize_t
    GetWindowLong.argtypes = [wintypes.HWND, ctypes.c_int]
    SetWindowLong.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_ssize_t]
else:
    GetWindowLong = user32.GetWindowLongW
    SetWindowLong = user32.SetWindowLongW


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD),
    ]


class INPUTUNION(ctypes.Union):
    _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT), ("hi", HARDWAREINPUT)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wintypes.DWORD), ("union", INPUTUNION)]


user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetParent.restype = wintypes.HWND
user32.GetParent.argtypes = [wintypes.HWND]


def _key_event(vk, scan, flags):
    inp = INPUT()
    inp.type = INPUT_KEYBOARD
    inp.union.ki = KEYBDINPUT(vk, scan, flags, 0, 0)
    return inp


def send_unicode(text):
    events = []
    # 按 UTF-16 码元发送，兼容代理对
    data = text.encode("utf-16-le")
    units = [int.from_bytes(data[i:i + 2], "little") for i in range(0, len(data), 2)]
    for unit in units:
        events.append(_key_event(0, unit, KEYEVENTF_UNICODE))
        events.append(_key_event(0, unit, KEYEVENTF_UNICODE | KEYEVENTF_KEYUP))
    if not events:
        return
    arr = (INPUT * len(events))(*events)
    user32.SendInput(len(events), arr, ctypes.sizeof(INPUT))


def send_vk(vk):
    events = [_key_event(vk, 0, 0), _key_event(vk, 0, KEYEVENTF_KEYUP)]
    arr = (INPUT * len(events))(*events)
    user32.SendInput(len(events), arr, ctypes.sizeof(INPUT))


LOWER = [
    "α", "β", "γ", "δ", "ε", "ζ", "η", "θ",
    "ι", "κ", "λ", "μ", "ν", "ξ", "ο", "π",
    "ρ", "σ", "ς", "τ", "υ", "φ", "χ", "ψ", "ω",
]
UPPER = [
    "Α", "Β", "Γ", "Δ", "Ε", "Ζ", "Η", "Θ",
    "Ι", "Κ", "Λ", "Μ", "Ν", "Ξ", "Ο", "Π",
    "Ρ", "Σ", "Σ", "Τ", "Υ", "Φ", "Χ", "Ψ", "Ω",
]
LOWER_TONOS = ["ά", "έ", "ή", "ί", "ό", "ύ", "ώ", "ϊ", "ϋ", "ΐ", "ΰ"]
UPPER_TONOS = ["Ά", "Έ", "Ή", "Ί", "Ό", "Ύ", "Ώ", "Ϊ", "Ϋ"]

# 数学符号分页。每个元素是要输入的文字；"lim" 这类按键会一次输入多个字符。
MATH_PAGES = [
    ("运算", [
        "+", "−", "×", "÷", "±", "∓", "·", "∗", "%",
        "‰", "!", ":", "∷", "°", "′", "″", "½", "⅓",
        "⅔", "¼", "¾", "⅕", "⅛", "(", ")", "[", "]",
        "{", "}", "|", "‖", "⟨", "⟩", "⌈", "⌉", "⌊",
        "⌋", "√", "∛", "∜", "²", "³", "ⁿ", "₀", "₁",
        "₂", "ₙ",
    ]),
    ("关系", [
        "=", "≠", "≈", "≡", "≢", "∼", "≃", "≅", "∝",
        "<", ">", "≤", "≥", "≪", "≫", "≮", "≯", "≰",
        "≱", "→", "←", "↔", "↑", "↓", "⇒", "⇐", "⇔",
        "↦", "∴", "∵", "∠", "∟", "⊥", "∥", "∦", "△",
        "≌", "□",
    ]),
    ("微积分", [
        "∫", "∬", "∭", "∮", "∯", "∰", "∑", "∏", "∐",
        "∂", "∇", "∞", "∆", "′", "″", "lim", "dx",
        "dy", "→", "←", "↑", "↓", "±", "∓", "·",
        "∘", "√", "∛", "²", "³", "ⁿ", "ε", "δ", "ℏ",
        "ℓ", "…",
    ]),
    ("集合逻辑", [
        "∈", "∉", "∋", "⊂", "⊆", "⊄", "⊃", "⊇", "⊅",
        "∪", "∩", "∅", "∁", "∀", "∃", "∄", "¬", "∧",
        "∨", "⊕", "⊗", "⊙", "⊤", "⊥", "⊢", "⊨", "ℕ",
        "ℤ", "ℚ", "ℝ", "ℂ", "∖", "△", "×", "⊻", "∎",
    ]),
]

BG = "#1e2430"
PANEL = "#1e2430"
KEY = "#2f3a4d"
KEY_HOVER = "#3d4d66"
KEY_FG = "#f4f7fb"
ACCENT = "#3d6df0"
ACCENT_HOVER = "#5680f5"
MUTED = "#9aa6b8"
BAR = "#171c26"
TAB = "#252d3c"
TAB_HOVER = "#334057"

COLS = 9


class GreekKeyboard:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(APP_NAME)
        self.root.configure(bg=BG)
        self.root.resizable(False, False)
        self.root.attributes("-topmost", True)
        # 去掉系统标题栏，避免和自定义标题栏上的关闭按钮重复
        self.root.overrideredirect(True)
        try:
            icon = _resource_path("app.ico")
            if os.path.exists(icon):
                self.root.iconbitmap(icon)
        except Exception:
            pass

        self.upper = False
        self.show_tonos = False
        self.last_target = None
        self.our_hwnd = None
        self.letter_buttons = []
        self.tonos_buttons = []
        self.page = 0
        self.tab_buttons = []
        self.math_frames = []

        self._build()
        self.root.update_idletasks()
        self._place_bottom_right()
        self.root.after(50, self._make_no_activate)
        self.root.after(200, self._remember_foreground)
        self.root.protocol("WM_DELETE_WINDOW", self.root.destroy)

    def _build(self):
        bar = tk.Frame(self.root, bg=BAR)
        bar.pack(fill="x")

        title = tk.Label(
            bar, text=APP_NAME, bg=BAR, fg=KEY_FG,
            font=("Microsoft YaHei UI", 11, "bold"), padx=12, pady=8,
        )
        title.pack(side="left")
        title.bind("<ButtonPress-1>", self._start_drag)
        title.bind("<B1-Motion>", self._on_drag)
        bar.bind("<ButtonPress-1>", self._start_drag)
        bar.bind("<B1-Motion>", self._on_drag)

        close = tk.Label(
            bar, text="✕", bg=BAR, fg=MUTED,
            font=("Segoe UI", 11), padx=12, pady=6, cursor="hand2",
        )
        close.pack(side="right")
        close.bind("<Button-1>", lambda e: self.root.destroy())
        close.bind("<Enter>", lambda e: close.configure(fg="#ff6b6b"))
        close.bind("<Leave>", lambda e: close.configure(fg=MUTED))

        hint = tk.Label(
            self.root,
            text="先点一下聊天框，再点下面的字母或符号，就会输入到光标处",
            bg=BG, fg=MUTED, font=("Microsoft YaHei UI", 9),
            anchor="w", padx=12, pady=6,
        )
        hint.pack(fill="x")

        tabs = tk.Frame(self.root, bg=BG, padx=10)
        tabs.pack(fill="x", pady=(0, 4))
        names = ["希腊字母"] + [name for name, _ in MATH_PAGES]
        for i, name in enumerate(names):
            tab = tk.Label(
                tabs, text=name, bg=TAB, fg=KEY_FG,
                font=("Microsoft YaHei UI", 9), cursor="hand2",
                padx=8, pady=4,
            )
            tab.pack(side="left", padx=2)
            tab.bind("<Button-1>", lambda e, idx=i: self._show_page(idx))
            tab.bind("<Enter>", lambda e, b=tab, idx=i: b.configure(bg=KEY_HOVER if self.page != idx else ACCENT_HOVER))
            tab.bind("<Leave>", lambda e, b=tab, idx=i: self._paint_tab(b, idx))
            self.tab_buttons.append(tab)

        self.body = tk.Frame(self.root, bg=BG)
        self.body.pack()

        self.greek_page = tk.Frame(self.body, bg=BG)
        self.grid = tk.Frame(self.greek_page, bg=BG, padx=10)
        self.grid.pack()

        # 25 个字母，每行 9 个
        for i in range(25):
            btn = self._make_key(self.grid, LOWER[i], lambda idx=i: self._type_letter(idx))
            r, c = divmod(i, COLS)
            btn.grid(row=r, column=c, padx=3, pady=3, sticky="nsew")
            self.letter_buttons.append(btn)

        self.tonos_frame = tk.Frame(self.greek_page, bg=BG, padx=10)

        for name, symbols in MATH_PAGES:
            frame = tk.Frame(self.body, bg=BG, padx=10)
            for i, sym in enumerate(symbols):
                btn = self._make_key(frame, sym, lambda s=sym: self._emit(s))
                if len(sym) > 1:
                    btn.configure(font=("Segoe UI", 12))
                r, c = divmod(i, COLS)
                btn.grid(row=r, column=c, padx=3, pady=3, sticky="nsew")
            self.math_frames.append(frame)

        controls = tk.Frame(self.root, bg=BG, padx=10, pady=8)
        controls.pack(fill="x")
        self.controls = controls

        self.case_btn = self._make_action(controls, "大写", self._toggle_case, width=8)
        self.case_btn.pack(side="left", padx=3)

        self.tonos_btn = self._make_action(controls, "声调", self._toggle_tonos, width=8)
        self.tonos_btn.pack(side="left", padx=3)

        space = self._make_action(controls, "空格", lambda: self._emit(" "), width=8)
        space.pack(side="left", padx=3)

        back = self._make_action(controls, "退格", lambda: self._emit_vk(0x08), width=8)
        back.pack(side="left", padx=3)

        enter = self._make_action(controls, "回车", lambda: self._emit_vk(0x0D), width=8)
        enter.pack(side="left", padx=3)

        self._show_page(0)

    def _paint_tab(self, btn, idx):
        if self.page == idx:
            btn.configure(bg=ACCENT, fg="white")
        else:
            btn.configure(bg=TAB, fg=KEY_FG)

    def _show_page(self, idx):
        self.page = idx
        self.greek_page.pack_forget()
        for frame in self.math_frames:
            frame.pack_forget()
        if idx == 0:
            self.greek_page.pack()
            self.case_btn.pack(side="left", padx=3, before=self.controls.winfo_children()[2])
            self.tonos_btn.pack(side="left", padx=3, before=self.controls.winfo_children()[2])
        else:
            self.math_frames[idx - 1].pack()
            self.case_btn.pack_forget()
            self.tonos_btn.pack_forget()
        for i, tab in enumerate(self.tab_buttons):
            self._paint_tab(tab, i)
        self.root.update_idletasks()
        self._place_bottom_right_if_offscreen()

    def _place_bottom_right_if_offscreen(self):
        # 切换分页后窗口高度会变，若底部超出屏幕就往上挪
        self.root.update_idletasks()
        h = self.root.winfo_height()
        y = self.root.winfo_y()
        sh = self.root.winfo_screenheight()
        if y + h > sh - 90:
            self.root.geometry(f"+{self.root.winfo_x()}+{max(10, sh - h - 90)}")

    def _make_key(self, parent, text, command):
        btn = tk.Label(
            parent, text=text, bg=KEY, fg=KEY_FG,
            font=("Segoe UI Symbol", 16), width=3, height=1,
            cursor="hand2", padx=4, pady=4,
        )
        btn.bind("<Button-1>", lambda e: command())
        btn.bind("<Enter>", lambda e: btn.configure(bg=KEY_HOVER))
        btn.bind("<Leave>", lambda e: btn.configure(bg=KEY))
        return btn

    def _make_action(self, parent, text, command, width=8):
        btn = tk.Label(
            parent, text=text, bg=ACCENT, fg="white",
            font=("Microsoft YaHei UI", 10), width=width,
            cursor="hand2", padx=4, pady=6,
        )
        btn.bind("<Button-1>", lambda e: command())
        btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=ACCENT_HOVER))
        btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=ACCENT))
        return btn

    def _place_bottom_right(self):
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = max(20, sw - w - 40)
        y = max(20, sh - h - 80)
        self.root.geometry(f"+{x}+{y}")

    def _toplevel_hwnd(self):
        hwnd = self.root.winfo_id()
        parent = user32.GetParent(hwnd)
        return parent or hwnd

    def _make_no_activate(self):
        self.our_hwnd = self._toplevel_hwnd()
        style = GetWindowLong(self.our_hwnd, GWL_EXSTYLE)
        style |= WS_EX_NOACTIVATE | WS_EX_TOOLWINDOW | WS_EX_TOPMOST
        SetWindowLong(self.our_hwnd, GWL_EXSTYLE, style)
        user32.SetWindowPos(
            self.our_hwnd, HWND_TOPMOST, 0, 0, 0, 0,
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE | SWP_FRAMECHANGED | SWP_SHOWWINDOW,
        )

    def _remember_foreground(self):
        hwnd = user32.GetForegroundWindow()
        if hwnd and self.our_hwnd and hwnd != self.our_hwnd:
            self.last_target = hwnd
        elif hwnd and not self.our_hwnd:
            self.last_target = hwnd
        self.root.after(150, self._remember_foreground)

    def _restore_target(self):
        fg = user32.GetForegroundWindow()
        if self.our_hwnd and fg == self.our_hwnd and self.last_target:
            user32.SetForegroundWindow(self.last_target)

    def _emit(self, text):
        self._restore_target()
        send_unicode(text)

    def _emit_vk(self, vk):
        self._restore_target()
        send_vk(vk)

    def _type_letter(self, idx):
        ch = UPPER[idx] if self.upper else LOWER[idx]
        self._emit(ch)

    def _type_tonos(self, idx):
        source = UPPER_TONOS if self.upper else LOWER_TONOS
        if idx < len(source):
            self._emit(source[idx])

    def _refresh_letters(self):
        source = UPPER if self.upper else LOWER
        for i, btn in enumerate(self.letter_buttons):
            btn.configure(text=source[i])
        self.case_btn.configure(text="小写" if self.upper else "大写")
        self._refresh_tonos()

    def _refresh_tonos(self):
        if not self.tonos_buttons:
            return
        source = UPPER_TONOS if self.upper else LOWER_TONOS
        for i, btn in enumerate(self.tonos_buttons):
            if i < len(source):
                btn.configure(text=source[i])
                btn.grid()
            else:
                btn.grid_remove()

    def _toggle_case(self):
        self.upper = not self.upper
        self._refresh_letters()

    def _toggle_tonos(self):
        self.show_tonos = not self.show_tonos
        if self.show_tonos:
            if not self.tonos_buttons:
                for i in range(len(LOWER_TONOS)):
                    btn = self._make_key(
                        self.tonos_frame, LOWER_TONOS[i],
                        lambda idx=i: self._type_tonos(idx),
                    )
                    r, c = divmod(i, COLS)
                    btn.grid(row=r, column=c, padx=3, pady=3)
                    self.tonos_buttons.append(btn)
            self.tonos_frame.pack(pady=(2, 0))
            self.tonos_btn.configure(text="收起声调")
            self._refresh_tonos()
        else:
            self.tonos_frame.pack_forget()
            self.tonos_btn.configure(text="声调")
        self.root.update_idletasks()
        self._place_bottom_right_if_offscreen()

    def _start_drag(self, event):
        self._drag_x = event.x_root - self.root.winfo_x()
        self._drag_y = event.y_root - self.root.winfo_y()

    def _on_drag(self, event):
        x = event.x_root - self._drag_x
        y = event.y_root - self._drag_y
        self.root.geometry(f"+{x}+{y}")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    GreekKeyboard().run()
