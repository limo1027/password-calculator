# -*- coding: utf-8 -*-
#有用的工具：密码计算器
from tkinter import *
from tkinter import font
from tkinter import simpledialog
from tkinter.filedialog import *
from tkinter import messagebox
import base64
import os
import sys
from pathlib import Path
import shutil
import subprocess
import ctypes
import random
import re
import hashlib
import threading
import time

# ==================== 主题管理系统 ====================

class ThemeManager:
    """主题管理器"""
    
    # 亮色主题
    LIGHT_THEME = {
        # 窗口和框架
        "window_bg": "#F5F7FA",
        "frame_bg": "#FFFFFF",
        
        # 输入框
        "entry_bg": "#FFFFDD",
        "entry_fg": "#333333",
        "entry_insert": "#FFB347",
        "entry_select_bg": "#7DB6E0",
        "entry_select_fg": "#FFFFFF",
        "entry_border": "#E0E0E0",  # 文本框边框颜色
        "entry_highlight": "#FFB347",  # 焦点边框颜色
        
        # 计算器按钮颜色
        "calc_colors": [
            ["#C9A77C", "#C9A77C", "#C9A77C", "#FFB347"],  # 第一行
            ["#7ECEA8", "#7ECEA8", "#7ECEA8", "#87BBA2"],  # 第二行
            ["#7DB6E0", "#7DB6E0", "#7DB6E0", "#6A93B8"],  # 第三行
            ["#D5A2C8", "#D5A2C8", "#D5A2C8", "#D291BC"],  # 第四行
            ["#FF6961", "#A6A6A6", "#77DD77", "#F8F9FA"]   # 功能键
        ],
        
        # 计算器悬停颜色
        "calc_hover_colors": [
            ["#D9B68C", "#D9B68C", "#D9B68C", "#FFC266"],  # 第一行
            ["#96DECB", "#96DECB", "#96DECB", "#9DCFB0"],  # 第二行
            ["#95C8EF", "#95C8EF", "#95C8EF", "#84A7CE"],  # 第三行
            ["#E5B2D8", "#E5B2D8", "#E5B2D8", "#E0A1CE"],  # 第四行
            ["#FF8080", "#C6C6C6", "#88EE88", "#FFFFFF"]   # 功能键
        ],
        
        # 文件管理器
        "file_bg": "#F5F7FA",
        "file_frame_bg": "#FFFFFF",
        "file_label_fg": "#4A5568",
        "file_button_bg": "#D5A2C8",
        "file_button_fg": "#FFFFFF",
        "file_button_active": "#C278AD",
        "file_listbox_bg": "#FFFFFF",
        "file_listbox_fg": "#2D3748",
        "file_listbox_select": "#7DB6E0",
        "file_border": "#E0E0E0",  # 文件管理器边框
        
        # 文件管理器按钮颜色
        "file_button_colors": [
            "#D5A2C8",  # 添加文件
            "#D5A2C8",  # 添加文件夹
            "#D5A2C8",  # 复制到
            "#D5A2C8",  # 打开
            "#FF6961",  # 删除 - 红色
            "#7DB6E0",  # 刷新列表 - 蓝色
            "#FFB347"   # 关闭 - 橙色
        ],
        
        # 文件管理器悬停颜色
        "file_button_hover": [
            "#E5B2D8",  # 添加文件
            "#E5B2D8",  # 添加文件夹
            "#E5B2D8",  # 复制到
            "#E5B2D8",  # 打开
            "#FF8080",  # 删除
            "#95C8EF",  # 刷新列表
            "#FFC266"   # 关闭
        ],
        
        # 其他
        "button_fg": "#FFFFFF",
        "accent_color": "#FFB347",
        "theme_name": "light",
        
        # 秘密空间按钮颜色（特殊处理）
        "secret_button_bg": "#77DD77",  # 绿色，表示进入秘密空间
        "secret_button_hover": "#88EE88"  # 亮绿色悬停
    }
    
    # 暗色主题
    DARK_THEME = {
        # 窗口和框架
        "window_bg": "#1E1E1E",
        "frame_bg": "#2D2D30",
        
        # 输入框
        "entry_bg": "#1F1F1D",
        "entry_fg": "#FFFFFF",
        "entry_insert": "#FFB347",
        "entry_select_bg": "#007ACC",
        "entry_select_fg": "#FFFFFF",
        "entry_border": "#3E3E42",  # 文本框边框颜色
        "entry_highlight": "#FFB347",  # 焦点边框颜色
        
        # 计算器按钮颜色
        "calc_colors": [
            ["#3E3E42", "#3E3E42", "#3E3E42", "#007ACC"],  # 第一行
            ["#3E3E42", "#3E3E42", "#3E3E42", "#007ACC"],  # 第二行
            ["#3E3E42", "#3E3E42", "#3E3E42", "#007ACC"],  # 第三行
            ["#3E3E42", "#3E3E42", "#3E3E42", "#007ACC"],  # 第四行
            ["#D9534F", "#5BC0DE", "#FF6B35", "#1E1E1E"]   # 功能键
        ],
        
        # 计算器悬停颜色
        "calc_hover_colors": [
            ["#505054", "#505054", "#505054", "#1C86EE"],  # 第一行
            ["#505054", "#505054", "#505054", "#1C86EE"],  # 第二行
            ["#505054", "#505054", "#505054", "#1C86EE"],  # 第三行
            ["#505054", "#505054", "#505054", "#1C86EE"],  # 第四行
            ["#C9302C", "#46B8DA", "#FF8C5A", "#1E1E1E"]   # 功能键
        ],
        
        # 文件管理器
        "file_bg": "#1E1E1E",
        "file_frame_bg": "#2D2D30",
        "file_label_fg": "#FFFFFF",
        "file_button_bg": "#3E3E42",
        "file_button_fg": "#FFFFFF",
        "file_button_active": "#505054",
        "file_listbox_bg": "#2D2D30",
        "file_listbox_fg": "#FFFFFF",
        "file_listbox_select": "#007ACC",
        "file_border": "#3E3E42",  # 文件管理器边框
        
        # 文件管理器按钮颜色
        "file_button_colors": [
            "#3E3E42",  # 添加文件
            "#3E3E42",  # 添加文件夹
            "#3E3E42",  # 复制到
            "#3E3E42",  # 打开
            "#D9534F",  # 删除 - 红色
            "#5BC0DE",  # 刷新列表 - 浅蓝
            "#FF6B35"   # 关闭 - 橙色
        ],
        
        # 文件管理器悬停颜色
        "file_button_hover": [
            "#505054",  # 添加文件
            "#505054",  # 添加文件夹
            "#505054",  # 复制到
            "#505054",  # 打开
            "#C9302C",  # 删除
            "#46B8DA",  # 刷新列表
            "#FF8C5A"   # 关闭
        ],
        
        # 其他
        "button_fg": "#FFFFFF",
        "accent_color": "#FF6B35",
        "theme_name": "dark",
        
        # 秘密空间按钮颜色（特殊处理）
        "secret_button_bg": "#4CAF50",  # 深绿色，表示进入秘密空间
        "secret_button_hover": "#66BB6A"  # 亮绿色悬停
    }
    
    @staticmethod
    def get_theme_by_time():
        """根据时间自动选择主题"""
        current_hour = time.localtime().tm_hour
        if 6 <= current_hour < 18:  # 白天（6:00-18:00）
            return ThemeManager.LIGHT_THEME
        else:  # 晚上（18:00-6:00）
            return ThemeManager.DARK_THEME
    
    @staticmethod
    def toggle_theme(current_theme):
        """切换主题"""
        if current_theme["theme_name"] == "light":
            return ThemeManager.DARK_THEME
        else:
            return ThemeManager.LIGHT_THEME

# ==================== 原有的工具函数 ====================

def get_icon_path():
    """智能获取图标路径，支持开发和打包环境"""
    
    # 方法1：尝试从当前目录加载（开发环境）
    icon_files = [
        "icon.ico"]
    
    # 先检查当前目录
    for icon_file in icon_files:
        if os.path.exists(icon_file):
            return icon_file
    
    # 方法2：如果是打包后的exe，尝试从临时目录加载
    if getattr(sys, 'frozen', False):
        # 打包后的exe模式
        
        # 检查exe同级目录
        exe_dir = os.path.dirname(sys.executable)
        for icon_file in icon_files:
            possible_path = os.path.join(exe_dir, icon_file)
            if os.path.exists(possible_path):
                return possible_path
    
    return None  # 找不到图标

def set_window_icon(window):
    """设置窗口图标"""
    icon_path = get_icon_path()
    if icon_path and os.path.exists(icon_path):
        try:
            window.iconbitmap(icon_path)
            current_icon = window.tk.call('wm', 'iconbitmap', window._w)
            return True
        except Exception as e:
            pass
    return False

def get_last_number(text):
    """返回字符串中最后的连续数字"""
    match = re.search(r'(\d+)$', text)
    return match.group(1) if match else None

def hide_file(file_path):
    """隐藏文件（添加隐藏和系统属性）"""
    try:
        subprocess.run(f'attrib +h +s "{file_path}"', shell=True, check=True)
    except subprocess.CalledProcessError:
        FILE_ATTRIBUTE_HIDDEN = 0x2
        FILE_ATTRIBUTE_SYSTEM = 0x4
        ctypes.windll.kernel32.SetFileAttributesW(file_path, FILE_ATTRIBUTE_HIDDEN | FILE_ATTRIBUTE_SYSTEM)

def hide_folder(folder_path):
    """隐藏文件夹及其所有内容"""
    def _hide():
        try:
            subprocess.run(f'attrib +h +s "{folder_path}" /s /d', shell=True, check=True)
        except:
            # Windows API方式
            hide_file(folder_path)
    
    thread = threading.Thread(target=_hide, daemon=True)
    thread.start()

def restore_file(file_path):
    """恢复文件可见性"""
    try:
        subprocess.run(f'attrib -h -s "{file_path}"', shell=True, check=True)
    except subprocess.CalledProcessError:
        FILE_ATTRIBUTE_NORMAL = 0x80
        ctypes.windll.kernel32.SetFileAttributesW(file_path, FILE_ATTRIBUTE_NORMAL)

def restore_folder(folder_path):
    """恢复文件夹及其所有内容"""
    restore_file(folder_path)

#加解密工具
def get_save_path():
    """获取跨平台的持久化存储路径"""
    if sys.platform == "win32":
        save_dir = Path.home() / "AppData" / "MyGame"
    else:  # macOS/Linux
        save_dir = Path.home() / ".local/share/MyGame"

    save_dir.mkdir(exist_ok=True)
    return save_dir

def get_mima_path():
    save_dir = get_save_path()
    return save_dir / "password"

def simple_encrypt(text, key):
    combined = text + key
    # 生成哈希值
    result = hashlib.sha256(combined.encode()).hexdigest()
    return result

# ==================== 全局变量 ====================

current_theme = None
window = None
root = None
calc_buttons = []  # 存储计算器按钮引用
frame = None  # 文件管理器框架
file_listbox = None  # 文件列表框
listbox_frame = None  # 列表框框架
theme_toggle_btn = None  # 主题切换按钮
file_manager_open = False  # 文件管理器是否打开
secret_dir = None  # 秘密目录

# ==================== 主题管理函数 ====================

def save_theme_preference():
    """保存主题偏好到文件"""
    try:
        theme_file = get_save_path() / "theme"
        if theme_file.exists():
            restore_file(theme_file)
        with open(theme_file, "w") as f:
            f.write(current_theme["theme_name"])
        hide_file(theme_file)
    except Exception as e:
        print(f"保存主题偏好失败: {e}")

def load_theme_preference():
    """加载主题偏好"""
    try:
        theme_file = get_save_path() / "theme"
        if theme_file.exists():
            restore_file(theme_file)
            with open(theme_file, "r") as f:
                theme_name = f.read().strip()
            hide_file(theme_file)
            
            if theme_name == "dark":
                return ThemeManager.DARK_THEME
            elif theme_name == "light":
                return ThemeManager.LIGHT_THEME
    except Exception as e:
        print(f"加载主题偏好失败: {e}")
    # 默认根据时间选择
    return ThemeManager.get_theme_by_time()

def toggle_global_theme():
    """全局切换主题"""
    global current_theme, window, root, calc_buttons, frame, file_listbox, listbox_frame, theme_toggle_btn
    
    # 切换主题
    current_theme = ThemeManager.toggle_theme(current_theme)
    
    # 保存主题偏好
    save_theme_preference()
    
    # 更新计算器界面
    if window and root:
        # 更新窗口
        window.config(bg=current_theme["window_bg"])
        
        # 更新根框架
        root.config(bg=current_theme["frame_bg"])
        
        # 更新输入框 - 修复文本框边框颜色
        for widget in root.winfo_children():
            if isinstance(widget, Entry):
                widget.config(
                    bg=current_theme["entry_bg"],
                    fg=current_theme["entry_fg"],
                    insertbackground=current_theme["entry_insert"],
                    selectbackground=current_theme["entry_select_bg"],
                    selectforeground=current_theme["entry_select_fg"],
                    highlightcolor=current_theme["entry_highlight"],  # 焦点边框颜色
                    highlightbackground=current_theme["entry_border"],  # 非焦点边框颜色
                    highlightthickness=1  # 边框厚度
                )
                break
        
        # 更新计算器按钮 - 特别注意等于键（秘密空间入口）
        for i, row_buttons in enumerate(calc_buttons):
            for j, btn in enumerate(row_buttons):
                if btn:
                    # 检查是否为等于键（进入秘密空间的按钮）
                    if btn.cget("text") == "=":
                        # 使用特殊的秘密空间按钮颜色
                        btn.config(
                            bg=current_theme["secret_button_bg"],
                            fg=current_theme["button_fg"],
                            activebackground=current_theme["secret_button_hover"]
                        )
                        
                        # 重新绑定悬停事件
                        normal_bg = current_theme["secret_button_bg"]
                        hover_bg = current_theme["secret_button_hover"]
                    else:
                        # 普通按钮
                        btn.config(
                            bg=current_theme["calc_colors"][i][j],
                            fg=current_theme["button_fg"],
                            activebackground=current_theme["calc_hover_colors"][i][j]
                        )
                        
                        # 重新绑定悬停事件
                        normal_bg = current_theme["calc_colors"][i][j]
                        hover_bg = current_theme["calc_hover_colors"][i][j]
                    
                    # 创建新的闭包函数
                    def make_hover_func(button, normal_color, hover_color):
                        def on_enter(e):
                            button.config(bg=hover_color)
                        def on_leave(e):
                            button.config(bg=normal_color)
                        return on_enter, on_leave
                    
                    on_enter, on_leave = make_hover_func(btn, normal_bg, hover_bg)
                    
                    # 解除旧绑定
                    btn.unbind("<Enter>")
                    btn.unbind("<Leave>")
                    
                    # 绑定新事件
                    btn.bind("<Enter>", on_enter)
                    btn.bind("<Leave>", on_leave)
        
        # 更新计算器界面的主题切换按钮
        if theme_toggle_btn:
            theme_toggle_btn.config(
                text="🌙 深色模式" if current_theme["theme_name"] == "light" else "☀️ 浅色模式",
                bg=current_theme["accent_color"],
                fg=current_theme["button_fg"]
            )
        
        # 更新计算器界面的信息标签
        for widget in root.winfo_children():
            if isinstance(widget, Label) and "当前主题:" in widget.cget("text"):
                widget.config(
                    bg=current_theme["frame_bg"],
                    fg=current_theme["entry_fg"]
                )
                break
    
    # 如果文件管理器打开，更新文件管理器
    if frame and file_listbox:
        update_file_manager_theme()

def update_file_manager_theme():
    """更新文件管理器主题"""
    global frame, file_listbox, listbox_frame, secret_dir
    
    if not frame or not file_listbox:
        return
    
    try:
        # 保存当前选择
        selection = file_listbox.curselection()
        selected_item = None
        if selection:
            selected_item = file_listbox.get(selection[0])
        
        # 更新frame背景
        frame.config(bg=current_theme["file_bg"])
        
        # 更新所有子控件
        for widget in frame.winfo_children():
            # 更新标签
            if isinstance(widget, Label):
                widget.config(
                    bg=current_theme["file_bg"],
                    fg=current_theme["file_label_fg"]
                )
            
            # 更新框架
            elif isinstance(widget, Frame):
                if widget == listbox_frame:
                    # 列表框框架 - 更新边框颜色
                    widget.config(
                        bg=current_theme["file_frame_bg"],
                        highlightbackground=current_theme["file_border"]
                    )
                    
                    # 更新列表框
                    for child in widget.winfo_children():
                        if isinstance(child, Listbox):
                            child.config(
                                bg=current_theme["file_listbox_bg"],
                                fg=current_theme["file_listbox_fg"],
                                selectbackground=current_theme["file_listbox_select"]
                            )
                else:
                    # 按钮框架或其他框架
                    widget.config(bg=current_theme["file_bg"])
                    
                    # 更新按钮框架中的按钮
                    for i, btn in enumerate(widget.winfo_children()):
                        if isinstance(btn, Button):
                            # 检查是否为关闭按钮
                            if btn.cget("text") == "关闭":
                                btn.config(
                                    bg=current_theme["accent_color"],
                                    fg=current_theme["button_fg"],
                                    activebackground=current_theme["file_button_active"]
                                )
                                
                                # 重新绑定悬停事件
                                normal_bg = current_theme["accent_color"]
                                hover_bg = current_theme["file_button_hover"][-1]  # 关闭按钮的悬停色
                            else:
                                color_idx = i % len(current_theme["file_button_colors"])
                                btn.config(
                                    bg=current_theme["file_button_colors"][color_idx],
                                    fg=current_theme["button_fg"],
                                    activebackground=current_theme["file_button_active"]
                                )
                                
                                # 重新绑定悬停事件
                                normal_bg = current_theme["file_button_colors"][color_idx]
                                hover_bg = current_theme["file_button_hover"][color_idx]
                            
                            # 创建新的闭包函数
                            def make_hover_func(button, normal_color, hover_color):
                                def on_enter(e):
                                    button.config(bg=hover_color)
                                def on_leave(e):
                                    button.config(bg=normal_color)
                                return on_enter, on_leave
                            
                            on_enter, on_leave = make_hover_func(btn, normal_bg, hover_bg)
                            
                            # 解除旧绑定
                            btn.unbind("<Enter>")
                            btn.unbind("<Leave>")
                            
                            # 绑定新事件
                            btn.bind("<Enter>", on_enter)
                            btn.bind("<Leave>", on_leave)
            
            # 更新主题切换按钮
            elif isinstance(widget, Button) and ("深色模式" in widget.cget("text") or "浅色模式" in widget.cget("text")):
                widget.config(
                    text="🌙️ 深色模式" if current_theme["theme_name"] == "light" else "☀️ 浅色模式",
                    bg=current_theme["accent_color"],
                    fg=current_theme["button_fg"]
                )
            
            # 更新信息标签
            elif isinstance(widget, Label) and "当前主题:" in widget.cget("text"):
                widget.config(
                    bg=current_theme["file_bg"],
                    fg=current_theme["file_label_fg"]
                )
            elif isinstance(widget, Entry):
                widget.config(
                  highlightcolor=current_theme["entry_highlight"],  # 焦点边框颜色
                  highlightbackground=current_theme["entry_border"],  # 非焦点边框颜色
                )
        
        # 强制更新显示
        frame.update_idletasks()
        
        # 恢复选择
        if selected_item:
            for i in range(file_listbox.size()):
                if file_listbox.get(i) == selected_item:
                    file_listbox.selection_set(i)
                    file_listbox.see(i)
                    break
        
    except Exception as e:
        print(f"更新文件管理器主题失败: {e}")

def auto_check_theme():
    """自动检查并切换主题（每小时检查一次）"""
    global current_theme, window
    
    if not window:
        return
    
    try:
        # 获取当前时间的主题
        time_theme = ThemeManager.get_theme_by_time()
        
        # 如果当前主题与时间主题不一致，则询问是否切换
        if current_theme["theme_name"] != time_theme["theme_name"]:
            # 询问用户是否切换
            response = messagebox.askyesno(
                "主题切换", 
                f"检测到现在是{'白天' if time_theme['theme_name'] == 'light' else '夜晚'}，是否切换到{time_theme['theme_name']}主题？"
            )
            
            if response:
                current_theme = time_theme
                toggle_global_theme()
        
        # 每小时检查一次
        window.after(3600000, auto_check_theme)
    
    except Exception as e:
        print(f"自动主题检查失败: {e}")
        # 出错后也继续检查
        window.after(3600000, auto_check_theme)

# ==================== 文件管理器（支持主题） ====================

def save_mimi_file():
    global frame, root, window, file_listbox, listbox_frame, secret_dir, file_manager_open, theme_toggle_btn
    
    secret_dir = get_save_path()
    file_manager_open = True
    
    def refresh_list():
        """刷新文件列表（显示文件和文件夹）"""
        
        if not file_listbox:
            return
            
        file_listbox.delete(0, END)
        if os.path.exists(secret_dir):
            for item in os.listdir(secret_dir):
                item_path = os.path.join(secret_dir, item)
                # 跳过密码文件
                if item == "password":
                    continue
                # 在名称后标注类型
                if os.path.isdir(item_path):
                    display_name = f"[文件夹] {item}"
                else:
                    display_name = f"[文件] {item}"
                file_listbox.insert(END, display_name)
    
    def add_file():
        """添加文件（移动）"""
        file_path = askopenfilename(title="选择要隐藏的文件")
        if file_path:
            try:
                filename = os.path.basename(file_path)
                dest_path = secret_dir / filename
                
                # 如果文件已存在，询问是否覆盖
                if dest_path.exists():
                    if not messagebox.askyesno("确认", f"文件 {filename} 已存在，是否覆盖？"):
                        return
                
                shutil.move(file_path, dest_path)
                messagebox.showinfo("成功", f"文件 {filename} 已添加到秘密空间")
                refresh_list()
                hide_folder(secret_dir)  # 重新隐藏
            except Exception as e:
                messagebox.showerror("错误", f"添加文件失败: {e}")
    
    def add_folder():
        """添加文件夹"""
        folder_path = askdirectory(title="选择要隐藏的文件夹")
        if folder_path:
            try:
                folder_name = os.path.basename(folder_path)
                dest_path = secret_dir / folder_name
                
                # 如果文件夹已存在，询问是否覆盖
                if dest_path.exists():
                    if not messagebox.askyesno("确认", f"文件夹 {folder_name} 已存在，是否覆盖？"):
                        return
                
                shutil.copytree(folder_path, dest_path)
                messagebox.showinfo("成功", f"文件夹 {folder_name} 已添加到秘密空间")
                refresh_list()
                hide_folder(secret_dir)
            except Exception as e:
                messagebox.showerror("错误", f"添加文件夹失败: {e}")
    
    def copy_file():
        """复制选中的文件到指定位置"""
        selection = file_listbox.curselection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一个项目")
            return
        
        display_name = file_listbox.get(selection[0])
        if display_name.startswith("[文件夹] "):
            filename = display_name[6:]
        else:
            filename = display_name[5:]
            
        file_path = secret_dir / filename
        
        # 临时恢复文件可见性
        restore_file(file_path)
        
        if os.path.isdir(file_path):
            # 对于文件夹，使用askdirectory
            dest_path = askdirectory(title="选择保存文件夹的位置")
            if dest_path:
                try:
                    dest_path = Path(dest_path) / filename
                    if os.path.exists(dest_path):
                        if not messagebox.askyesno("确认", f"目标位置已存在 {filename}，是否覆盖？"):
                            restore_file(file_path)
                            hide_file(file_path)
                            return
                    shutil.copytree(file_path, dest_path)
                    messagebox.showinfo("成功", f"文件夹已复制到: {dest_path}")
                except Exception as e:
                    messagebox.showerror("错误", f"复制文件夹失败: {e}")
        else:
            # 对于文件，使用asksaveasfilename
            dest_path = asksaveasfilename(
                title="选择保存位置",
                initialfile=filename,
                defaultextension=os.path.splitext(filename)[1]
            )
            
            if dest_path:
                try:
                    shutil.copy2(file_path, dest_path)
                    messagebox.showinfo("成功", f"文件已复制到: {dest_path}")
                except Exception as e:
                    messagebox.showerror("错误", f"复制文件失败: {e}")
        
        # 重新隐藏文件
        hide_file(file_path)
    
    def run_file():
        """运行选中的文件"""
        selection = file_listbox.curselection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一个项目")
            return
        
        display_name = file_listbox.get(selection[0])
        if display_name.startswith("[文件夹] "):
            filename = display_name[6:]
        else:
            filename = display_name[5:]
            
        file_path = secret_dir / filename
        
        if os.path.isdir(file_path):
            # 打开文件夹
            restore_file(file_path)
            try:
                os.startfile(str(file_path)) if sys.platform == "win32" else subprocess.Popen(['open', str(file_path)])
                messagebox.showinfo("成功", f"正在打开文件夹: {filename}")
            except Exception as e:
                messagebox.showerror("错误", f"打开文件夹失败: {e}")
            finally:
                # 延迟重新隐藏
                window.after(3000, lambda: hide_file(file_path))
        else:
            # 打开文件
            restore_file(file_path)
            try:
                # 检查是否为可执行文件
                if sys.platform == "win32" and filename.lower().endswith(('.exe', '.bat', '.cmd', '.msi')):
                    subprocess.Popen([str(file_path)], cwd=secret_dir)
                else:
                    os.startfile(str(file_path)) if sys.platform == "win32" else subprocess.Popen(['open', str(file_path)])
                messagebox.showinfo("成功", f"正在打开: {filename}")
            except Exception as e:
                messagebox.showerror("错误", f"打开文件失败: {e}")
            finally:
                window.after(3000, lambda: hide_file(file_path))
    
    def delete_file():
        """删除选中的文件"""
        selection = file_listbox.curselection()
        if not selection:
            messagebox.showwarning("提示", "请先选择一个项目")
            return
        
        display_name = file_listbox.get(selection[0])
        if display_name.startswith("[文件夹] "):
            filename = display_name[6:]
        else:
            filename = display_name[5:]
            
        file_path = secret_dir / filename
        
        if messagebox.askyesno("确认删除", f"确定要删除 {filename} 吗？"):
            try:
                restore_file(file_path)  # 先恢复可见性
                if os.path.isdir(file_path):
                    shutil.rmtree(file_path)
                else:
                    os.remove(file_path)
                messagebox.showinfo("成功", f"{'文件夹' if os.path.isdir(file_path) else '文件'} {filename} 已删除")
                refresh_list()
            except Exception as e:
                messagebox.showerror("错误", f"删除失败: {e}")
    
    def destroy():
        global frame, file_manager_open
        if frame:
            frame.pack_forget()
            frame.destroy()
            frame = None
            file_listbox = None
            listbox_frame = None
        if root:
            root.pack()
        file_manager_open = False
    
    # 销毁旧的frame（如果存在）
    if frame:
        frame.pack_forget()
        frame.destroy()
        frame = None
        file_listbox = None
        listbox_frame = None
    
    # 创建新的frame
    frame = Frame(window, bg=current_theme["file_bg"])
    frame.pack(fill=BOTH, expand=True, padx=15, pady=15)
    
    if root:
        root.pack_forget()
    
    # 标题标签
    title_label = Label(frame, text="隐藏的文件列表:", font=("Arial", 12, "bold"),
          bg=current_theme["file_bg"], fg=current_theme["file_label_fg"])
    title_label.pack(anchor=W, pady=(0, 10))
    
    # 文件列表框 - 带滚动条
    listbox_frame = Frame(frame, bg=current_theme["file_frame_bg"], relief="solid", bd=1,
                         highlightbackground=current_theme["file_border"], highlightthickness=1)
    listbox_frame.pack(fill=BOTH, expand=True, pady=5)
    
    scrollbar = Scrollbar(listbox_frame)
    scrollbar.pack(side=RIGHT, fill=Y)
    
    file_listbox = Listbox(listbox_frame, height=15, bg=current_theme["file_listbox_bg"],
                           fg=current_theme["file_listbox_fg"], selectbackground=current_theme["file_listbox_select"],
                           yscrollcommand=scrollbar.set, font=("Arial", 10),
                           selectforeground=current_theme["button_fg"],
                           relief="flat")
    file_listbox.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.config(command=file_listbox.yview)
    
    # 按钮框架
    btn_frame = Frame(frame, bg=current_theme["file_bg"])
    btn_frame.pack(fill=X, pady=10)
    
    functions = [add_file, add_folder, copy_file, run_file, delete_file, refresh_list, destroy]
    buttons_text = ["添加文件", "添加文件夹", "复制到...", "打开", "删除", "刷新列表", "关闭"]
    
    # 创建按钮
    for i, text in enumerate(buttons_text):
        btn = Button(btn_frame, text=text, command=functions[i], width=12,
                    bg=current_theme["file_button_colors"][i % len(current_theme["file_button_colors"])], 
                    fg=current_theme["button_fg"], bd=1,
                    activebackground=current_theme["file_button_active"],
                    activeforeground=current_theme["button_fg"])
        
        # 添加悬停效果
        normal_bg = current_theme["file_button_colors"][i % len(current_theme["file_button_colors"])]
        hover_bg = current_theme["file_button_hover"][i % len(current_theme["file_button_hover"])]
        
        # 特殊处理关闭按钮
        if text == "关闭":
            normal_bg = current_theme["accent_color"]
            btn.config(bg=normal_bg)
        
        def make_hover_func(button, normal_color, hover_color):
            def on_enter(e):
                button.config(bg=hover_color)
            def on_leave(e):
                button.config(bg=normal_color)
            return on_enter, on_leave
        
        on_enter, on_leave = make_hover_func(btn, normal_bg, hover_bg)
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        
        btn.pack(side=LEFT, padx=2)
    
    # 添加主题切换按钮
    theme_btn_text = "🌙️ 深色模式" if current_theme["theme_name"] == "light" else "☀️ 浅色模式"
    file_theme_btn = Button(frame, text=theme_btn_text, command=toggle_global_theme,
                      bg=current_theme["accent_color"], fg=current_theme["button_fg"],
                      font=("Arial", 10), bd=1)
    file_theme_btn.pack(pady=(5, 0))
    

    # 初始刷新列表
    refresh_list()

# ==================== 计算器主界面 ====================

def make_jisuanqi():
    global window, root, current_theme, calc_buttons, theme_toggle_btn, file_manager_open, frame
    
    # 加载主题
    current_theme = load_theme_preference()
    
    def on_button_click(char, event=""):
        nonlocal open_mima, change_password_mode, stored_password_hash, yaowen

        entry.config(state=NORMAL)
        current_input = entry.get()

        # 检测修改密码的触发条件：输入 "**="
        if char == '=' and current_input == "**":
            # 进入修改密码模式
            change_password_mode = True
            open_mima = False
            entry.config(validate='none')
            entry.delete(0, END)
            entry.insert(END, "输入旧密码:")
            entry.config(validate='key')
            return

        # 处理修改密码模式
        if change_password_mode:
            if current_input.startswith("输入旧密码:"):
                # 用户正在输入旧密码
                old_password = current_input[6:]  # 去掉"输入旧密码:"

                # 验证旧密码
                if not old_password.isdigit():
                    entry.config(validate='none')
                    entry.delete(0, END)
                    entry.insert(END, "旧密码必须是数字")
                    entry.config(validate='key')
                    return

                encrypted_input = simple_encrypt(old_password, yaowen)

                if encrypted_input == stored_password_hash:
                    # 旧密码正确，提示输入新密码
                    entry.config(validate='none')
                    entry.delete(0, END)
                    entry.insert(END, "输入新密码:")
                    entry.config(validate='key')
                else:
                    # 旧密码错误
                    entry.config(validate='none')
                    entry.delete(0, END)
                    entry.insert(END, "Error")
                    entry.config(validate='key')
                    change_password_mode = False
                return

            elif current_input.startswith("输入新密码:"):
                # 用户正在输入新密码
                new_password = current_input[6:]  # 去掉"输入新密码:"

                # 验证新密码格式
                if not new_password.isdigit():
                    entry.config(validate='none')
                    entry.delete(0, END)
                    entry.insert(END, "Error")
                    entry.config(validate='key')
                    change_password_mode = False
                    return

                # 生成新的加密密码
                new_yao = random.randint(1, 9)
                new_encrypted_hash = simple_encrypt(new_password, str(new_yao))

                try:
                    # 保存新密码
                    restore_file(get_mima_path())
                    with open(get_mima_path(), "w") as file:
                        file.write(new_encrypted_hash + str(new_yao))

                    # 更新内存中的密码
                    stored_password_hash = new_encrypted_hash
                    yaowen = str(new_yao)

                    # 重新隐藏密码文件
                    hide_file(get_mima_path())
                    entry.config(validate='none')
                    entry.delete(0, END)
                    entry.insert(END, "密码修改成功!")
                    entry.config(validate='key')
                    change_password_mode = False

                    # 延迟清除消息
                    entry.delete(0, END)

                except Exception as e:
                    entry.config(validate='none')
                    entry.delete(0, END)
                    entry.insert(END, f"保存失败")
                    entry.config(validate='key')
                    change_password_mode = False
                return

            # 如果不在特定提示状态，但仍在修改密码模式，返回正常输入
            return

        if char == '=':
            if open_mima and current_input.endswith('.'):
                # 已经开启了密码模式，验证用户输入的原始密码
                user_password = current_input.rstrip('.')

                # 验证是否是数字
                if not user_password.isdigit():
                    entry.config(validate='none')
                    entry.delete(0, END)
                    entry.insert(END, "密码必须是数字")
                    entry.config(validate='key')
                    return

                # 对用户输入的密码使用yao进行加密
                encrypted_input = simple_encrypt(user_password, yaowen)
                # 与存储的hash进行比较
                if encrypted_input == stored_password_hash:
                    entry.config(validate='none')
                    entry.insert(END, "0")
                    entry.config(validate='key')
                    # 打开秘密空间
                    save_mimi_file()
                else:
                    entry.config(validate='none')
                    entry.insert(END, "0")
                    entry.config(validate='key')
                    open_mima = False
                return

            if current_input == "*****":
                # 开启密码模式
                entry.config(validate='none')
                open_mima = True
                change_password_mode = False
                entry.delete(0, END)
                entry.insert(END, "Error")
                entry.config(validate='key')
                return

            try:
                # 正常计算
                entry.config(validate='none')
                result = eval(current_input)
                entry.delete(0, END)
                entry.insert(END, str(result))
                entry.config(validate='key')
            except:
                entry.config(validate='none')
                entry.delete(0, END)
                entry.insert(END, "Error")
                entry.config(validate='key')
        elif char == 'C':
            entry.config(validate='none')
            entry.delete(0, END)
            entry.config(validate='key')

        elif char == '⌫':
            entry.config(validate='none')
            entry.delete(0, END)
            entry.insert(END, current_input[:-1])
            entry.config(validate='key')

        entry.insert(END, char)

    def validate_input(char):
        """验证输入字符是否合法"""
        allowed_chars = "0123456789+-*/.%()"
        control_keys = {'BackSpace', 'Delete', 'Left', 'Right', 'Home', 'End', 'Tab'}
        return char in allowed_chars or char in control_keys

    # 获取或设置密码
    stored_password_hash = None
    yaowen = None

    if not os.path.exists(get_mima_path()):
        # 第一次运行，设置密码
        while True:
            password_input = simpledialog.askstring("设置密码", "请输入数字密码:")
            if password_input and password_input.isdigit():
                yao = random.randint(1, 9)
                # 对密码进行加密
                encrypted_hash = simple_encrypt(password_input, str(yao))
                password_to_save = encrypted_hash + str(yao)

                try:
                    # 确保目录存在
                    get_save_path().mkdir(parents=True, exist_ok=True)

                    # 保存密码文件
                    with open(get_mima_path(), "w") as file:
                        file.write(password_to_save)

                    # 设置密码变量
                    stored_password_hash = encrypted_hash
                    yaowen = str(yao)

                    # 隐藏密码文件
                    hide_file(get_mima_path())

                    break
                except Exception as e:
                    pass
            else:
                if password_input is None:
                    # 用户取消了
                    sys.exit(0)
                messagebox.showerror("错误", "密码必须是纯数字！")
    else:
        # 读取已存在的密码
        restore_file(get_mima_path())
        try:
            with open(get_mima_path(), "r") as file:
                password_str = file.read().strip()

            # 分离hash和yao
            # 找到最后的数字序列（yao）
            match = re.search(r'(\d+)$', password_str)
            if match:
                yaowen = match.group(1)[-1]
                stored_password_hash = password_str[:-len(yaowen)]

            else:
                # 如果格式不对，使用默认值
                yaowen = "7"
                stored_password_hash = password_str
            # 重新隐藏密码文件
            hide_file(get_mima_path())

        except Exception as e:
            # 使用默认值
            stored_password_hash = ""
            yaowen = "7"

    # 创建计算器界面
    window = Tk()
    window.title("计算器")
    window.resizable(False, False)
    window.config(bg=current_theme["window_bg"])
    


    # 主内容区域
    root = Frame(window, bg=current_theme["frame_bg"], padx=15, pady=15)
    root.pack(fill=BOTH, expand=True)
    open_mima = False
    change_password_mode = False

    # 设置字体
    entry_font = font.Font(size=20, weight="bold")
    button_font = font.Font(size=15)

    # 注册验证函数
    vcmd = (root.register(validate_input), '%S')

    # 创建输入框 - 修复文本框边框颜色
    entry = Entry(root, width=20, font=entry_font, justify='right', bd=0,
                  validate='key', validatecommand=vcmd,
                  bg=current_theme["entry_bg"], 
                  fg=current_theme["entry_fg"],
                  insertbackground=current_theme["entry_insert"],
                  selectbackground=current_theme["entry_select_bg"],
                  selectforeground=current_theme["entry_select_fg"],
                  relief="solid",
                  highlightcolor=current_theme["entry_highlight"],  # 焦点边框颜色
                  highlightbackground=current_theme["entry_border"],  # 非焦点边框颜色
                  highlightthickness=0)  # 边框厚度
    entry.grid(row=0, column=0, columnspan=4, padx=5, pady=(0, 15), sticky='ew')
    entry.bind("<Return>", lambda event: on_button_click('='))

    # 按钮布局
    buttons = [
        ('7', '8', '9', '/'),
        ('4', '5', '6', '*'),
        ('1', '2', '3', '-'),
        ('0', '00', '.', '+'),
        ('C', '⌫', '=', '')
    ]

    # 重置按钮存储
    calc_buttons = [[None for _ in range(4)] for _ in range(5)]
    
    # 创建按钮 - 特别注意等于键（秘密空间入口）
    for i, row in enumerate(buttons):
        for j, char in enumerate(row):
            if char:
                display_char = char
                
                # 检查是否为等于键（进入秘密空间的按钮）
                if char == "=":
                    # 使用特殊的秘密空间按钮颜色
                    btn_bg = current_theme["secret_button_bg"]
                    btn_active = current_theme["secret_button_hover"]
                else:
                    # 普通按钮
                    btn_bg = current_theme["calc_colors"][i][j]
                    btn_active = current_theme["calc_hover_colors"][i][j]
                
                btn = Button(root, text=display_char, font=button_font, width=5, height=2,
                             bg=btn_bg, 
                             command=lambda c=char: on_button_click(c),
                             relief="raised", fg=current_theme["button_fg"], bd=2,
                             activebackground=btn_active,
                             activeforeground=current_theme["button_fg"])
                
                # 存储按钮引用
                calc_buttons[i][j] = btn
                
                # 添加悬停效果
                if char == "=":
                    normal_bg = current_theme["secret_button_bg"]
                    hover_bg = current_theme["secret_button_hover"]
                else:
                    normal_bg = current_theme["calc_colors"][i][j]
                    hover_bg = current_theme["calc_hover_colors"][i][j]
                
                def make_hover_func(button, normal_color, hover_color):
                    def on_enter(e):
                        button.config(bg=hover_color)
                    def on_leave(e):
                        button.config(bg=normal_color)
                    return on_enter, on_leave
                
                on_enter, on_leave = make_hover_func(btn, normal_bg, hover_bg)
                
                btn.bind("<Enter>", on_enter)
                btn.bind("<Leave>", on_leave)
                
                if char == "=":
                    btn.grid(row=i+1, column=j, padx=2, pady=2, columnspan=2, sticky='nsew')
                else:
                    btn.grid(row=i+1, column=j, padx=2, pady=2, sticky='nsew')
    
    # 添加主题切换按钮
    theme_btn_text = "🌙️ 深色模式" if current_theme["theme_name"] == "light" else "☀️ 浅色模式"
    theme_toggle_btn = Button(root, text=theme_btn_text, command=toggle_global_theme,
                             bg=current_theme["accent_color"], fg=current_theme["button_fg"],
                             font=("Arial", 11, "bold"), bd=2, padx=10, pady=5,
                             activebackground=current_theme["accent_color"])
    theme_toggle_btn.grid(row=6, column=0, columnspan=4, pady=(15, 10), sticky='ew')
    
    

    # 设置网格权重
    root.grid_rowconfigure(0, weight=0)
    for i in range(1, 6):
        root.grid_rowconfigure(i, weight=1)
    for j in range(4):
        root.grid_columnconfigure(j, weight=1)

    # 运行主循环
    set_window_icon(window)
    
    # 启动自动主题检查
    window.after(1000, auto_check_theme)
    
    window.mainloop()

if __name__ == "__main__":
    make_jisuanqi()
