# # 这是一个示例 Python 脚本。
#
# # 按 Shift+F10 执行或将其替换为您的代码。
# # 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
#
#
# def print_hi(name):
#     # 在下面的代码行中使用断点来调试脚本。
#     print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
#
#
# # 按装订区域中的绿色按钮以运行脚本。
# if __name__ == '__main__':
#     print_hi('PyCharm')
#
# # 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
import random
import tkinter as tk

# 提示语列表
messages = [
    "玩一次剧本杀",
    "去滑雪",
    "期待我们下次见面",
    "养一只小狗",
    "去一次海洋馆",
    "去爬雪山",
    "愿所有梦想成真",
    "去看日出",
    "去一次北京",
    "有一辆摩托车",
    "骑车去拉萨",
    "看一次话剧",
    "时间都很珍贵",
    "每天今天幸运",
    "养盆花",
    "和喜欢的女孩表白",
    "火锅吃到饱",
    "看完一场电影",
    "慢慢来",
    "今天也加油",
    "看一场演唱会",
    "小挫折而已",
    "累了就休息下",
    "的坚持，终有所得",
    "每天进步一点点",
    "自己值得温柔对待",
    "30岁前一定去趟拉萨",
]

# 背景色列表
bg_colors = ["#FFC0CB", "#ADD8E6", "#FFB6C1", "#B0E0E6"]

# 弹窗计数器和最大数量设置
popup_count = 0
max_popups = 200  # 这里可以设置你想要的最大弹窗数量


def create_popup(root):
    global popup_count
    if popup_count >= max_popups:
        return  # 达到最大数量则不再创建

    # 随机选择内容和样式
    msg = random.choice(messages)
    bg = random.choice(bg_colors)
    font_size = random.randint(12, 16)

    # 创建弹窗
    popup = tk.Toplevel(root)
    popup.title("温馨提示")  # 统一窗口名
    popup.configure(bg=bg)

    # 随机位置
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = random.randint(50, screen_width - 200)
    y = random.randint(50, screen_height - 100)
    popup.geometry(f"250x100+{x}+{y}")  # 窗口大小：宽200，高100

    # 添加文字
    label = tk.Label(
        popup,
        text=msg,
        bg=bg,
        font=("楷体", font_size),
        wraplength=100
    )
    label.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    popup_count += 1  # 每创建一个弹窗就增加计数


# 创建弹窗
def create_next_popup(root):
    global popup_count
    if popup_count < max_popups:  # 只有没达到最大数量时才继续创建
        create_popup(root)
        root.after(100, create_next_popup, root)  # 100毫秒后创建下一个


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    create_next_popup(root)
    root.mainloop()