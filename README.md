# 希腊字母数学键盘

一个 Windows 小工具。打开后会显示一个置顶的键盘窗口，里面有希腊字母，以及从小学到大学常用的数学符号和运算符。先点一下聊天框或其他输入框，再点键盘上的字母或符号，它们就会输入到光标所在的位置。点击键盘时不会抢走原来输入框的焦点。

## 下载

Windows 用户可以直接下载打包好的程序，无需安装 Python。

- 最新版本：[Releases 页面](https://github.com/Carlos-2564/greek-letter-math-keyboard/releases/latest)
- 直接下载程序：[greek-letter-math-keyboard.exe](https://github.com/Carlos-2564/greek-letter-math-keyboard/releases/latest/download/greek-letter-math-keyboard.exe)
- 完整压缩包：[greek-letter-math-keyboard-v1.1.0.zip](https://github.com/Carlos-2564/greek-letter-math-keyboard/releases/download/v1.1.0/greek-letter-math-keyboard-v1.1.0.zip)

下载后双击 `greek-letter-math-keyboard.exe` 即可打开。如果下载到的是压缩包，解开后里面的程序文件名是 `希腊字母数学键盘.exe`。

## 使用方法

1. 双击桌面上的“希腊字母数学键盘”快捷方式，或双击 `希腊字母数学键盘.exe` 打开软件。
2. 先用鼠标点一下要输入的聊天框或其他输入框，让光标停在里面。
3. 再点键盘上的希腊字母或数学符号，它们会出现在刚才的光标位置。
4. 窗口上方有五个分页：「希腊字母」「运算」「关系」「微积分」「集合逻辑」。点分页名称即可切换。
5. 在「希腊字母」分页里，点「大写」可以切换大小写，点「声调」可以显示带声调的字母，例如 ά、έ。
6. 空格、退格、回车也可以直接点。
7. 拖动顶部标题可以移动窗口。点右上角的关闭按钮可以关掉软件。

## 包含的希腊字母

- 小写：α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ σ ς τ υ φ χ ψ ω
- 大写：Α Β Γ Δ Ε Ζ Η Θ Ι Κ Λ Μ Ν Ξ Ο Π Ρ Σ Τ Υ Φ Χ Ψ Ω
- 带声调的小写：ά έ ή ί ό ύ ώ ϊ ϋ ΐ ΰ
- 带声调的大写：Ά Έ Ή Ί Ό Ύ Ώ Ϊ Ϋ

## 包含的数学符号和运算符

- 运算：+ − × ÷ ± ∓ · ∗ % ‰ ! : ∷ ° ′ ″ ½ ⅓ ⅔ ¼ ¾ ⅕ ⅛ ( ) [ ] { } | ‖ ⟨ ⟩ ⌈ ⌉ ⌊ ⌋ √ ∛ ∜ ² ³ ⁿ ₀ ₁ ₂ ₙ
- 关系：= ≠ ≈ ≡ ≢ ∼ ≃ ≅ ∝ < > ≤ ≥ ≪ ≫ ≮ ≯ ≰ ≱ → ← ↔ ↑ ↓ ⇒ ⇐ ⇔ ↦ ∴ ∵ ∠ ∟ ⊥ ∥ ∦ △ ≌ □
- 微积分：∫ ∬ ∭ ∮ ∯ ∰ ∑ ∏ ∐ ∂ ∇ ∞ ∆ ′ ″ lim dx dy → ← ↑ ↓ ± ∓ · ∘ √ ∛ ² ³ ⁿ ε δ ℏ ℓ …
- 集合逻辑：∈ ∉ ∋ ⊂ ⊆ ⊄ ⊃ ⊇ ⊅ ∪ ∩ ∅ ∁ ∀ ∃ ∄ ¬ ∧ ∨ ⊕ ⊗ ⊙ ⊤ ⊥ ⊢ ⊨ ℕ ℤ ℚ ℝ ℂ ∖ △ × ⊻ ∎

「lim」「dx」「dy」这三个按键会一次输入对应的几个字母。

## 从源码运行

需要 Windows，以及带 tkinter 的 Python 3。

```bat
python greek_keyboard.py
```

也可以双击 `启动希腊字母数学键盘.vbs`。这个启动脚本默认使用 `D:\Anaconda\pythonw.exe`；如果那个位置没有 Python，会改用系统里的 `pythonw.exe`。

## 打包成 exe

在项目目录里执行：

```bat
pyinstaller --noconfirm --clean --onefile --windowed --icon app.ico --add-data "app.ico;." --name 希腊字母数学键盘 greek_keyboard.py
```

生成的程序在 `dist\希腊字母数学键盘.exe`。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `greek_keyboard.py` | 键盘程序源码 |
| `希腊字母数学键盘.exe` | 打包好的 Windows 程序 |
| `app.ico` | 软件图标 |
| `icon.png` | 图标预览 |
| `启动希腊字母数学键盘.vbs` | 从源码启动、不显示命令行窗口 |
| `使用说明.txt` | 简短使用说明 |
