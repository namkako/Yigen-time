import tkinter as tk
from datetime import datetime, timedelta

EPOCH_OFFSET_YEARS = 150
DAY_CUTOFF_HOUR = 6  # ก่อน 06:00 นับเป็น 24:00-29:59 ของวันก่อนหน้า

MONTH_LENGTHS_COMMON = [14, 14, 35, 20, 50, 15, 50, 50, 25, 31, 50, 10, 1]
MONTH_LENGTHS_LEAP = [14, 15, 35, 20, 50, 15, 50, 50, 25, 31, 50, 10, 1]

clock_mode = "30h"      # "30h" | "24h"
date_format = "Y/D/M"   # "Y/D/M" | "Y/M/D" | "D/M/Y"

def is_leap_year(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def map_to_custom_month_day(dt: datetime):
    lengths = MONTH_LENGTHS_LEAP if is_leap_year(dt.year) else MONTH_LENGTHS_COMMON
    day_of_year = dt.timetuple().tm_yday  # 1..366
    remaining = day_of_year
    for month_idx, length in enumerate(lengths, start=1):
        if remaining <= length:
            return month_idx, remaining
        remaining -= length
    return 13, 1

def format_date_part(yigen_year: int, custom_month: int, custom_day: int) -> str:
    y = f"{yigen_year:04d}"
    d = f"{custom_day:02d}"
    m = f"{custom_month:02d}"
    if date_format == "Y/M/D":
        return f"{y}/{m}/{d}"
    if date_format == "D/M/Y":
        return f"{d}/{m}/{y}"
    return f"{y}/{d}/{m}"  # Y/D/M

def format_yigen_clock():
    now = datetime.now()

    if clock_mode == "30h":
        if now.hour < DAY_CUTOFF_HOUR:
            eff_dt = now - timedelta(days=1)
            disp_hour = now.hour + 24
            hour_tag = "30h·夜"
        else:
            eff_dt = now
            disp_hour = now.hour
            hour_tag = "30h"
        time_part = f"{disp_hour:02d}:{now.minute:02d} {hour_tag}"
    else:
        eff_dt = now
        time_part = f"{now.hour:02d}:{now.minute:02d} 24h"

    yigen_year = eff_dt.year + EPOCH_OFFSET_YEARS
    custom_month, custom_day = map_to_custom_month_day(eff_dt)
    date_part = format_date_part(yigen_year, custom_month, custom_day)
    return f"{time_part}\n{date_part}"

root = tk.Tk()
root.overrideredirect(True)
root.attributes("-topmost", True)
root.configure(bg="#202020")

lbl = tk.Label(
    root,
    text="",
    font=("Segoe UI", 9),
    fg="#ffffff",
    bg="#202020",
    justify="right",
    padx=8,
    pady=2,
)
lbl.pack()

menu = tk.Menu(root, tearoff=0, bg="#2b2b2b", fg="#ffffff", activebackground="#3f3f3f")

clock_var = tk.StringVar(value=clock_mode)
date_var = tk.StringVar(value=date_format)

def set_clock_mode(mode: str):
    global clock_mode
    clock_mode = mode
    clock_var.set(mode)
    refresh()

def set_date_format(fmt: str):
    global date_format
    date_format = fmt
    date_var.set(fmt)
    refresh()

clock_menu = tk.Menu(menu, tearoff=0, bg="#2b2b2b", fg="#ffffff", activebackground="#3f3f3f")
clock_menu.add_radiobutton(label="30h (ตัด 06:00)", variable=clock_var, value="30h", command=lambda: set_clock_mode("30h"))
clock_menu.add_radiobutton(label="24h ปกติ", variable=clock_var, value="24h", command=lambda: set_clock_mode("24h"))

date_menu = tk.Menu(menu, tearoff=0, bg="#2b2b2b", fg="#ffffff", activebackground="#3f3f3f")
date_menu.add_radiobutton(label="Y/D/M (เดิม)", variable=date_var, value="Y/D/M", command=lambda: set_date_format("Y/D/M"))
date_menu.add_radiobutton(label="Y/M/D", variable=date_var, value="Y/M/D", command=lambda: set_date_format("Y/M/D"))
date_menu.add_radiobutton(label="D/M/Y", variable=date_var, value="D/M/Y", command=lambda: set_date_format("D/M/Y"))

menu.add_cascade(label="โหมดเวลา", menu=clock_menu)
menu.add_cascade(label="รูปแบบวันที่", menu=date_menu)
menu.add_separator()
menu.add_command(label="ปิดวิดเจ็ต", command=root.destroy)

def show_menu(event):
    try:
        menu.tk_popup(event.x_root, event.y_root)
    finally:
        menu.grab_release()

lbl.bind("<Button-3>", show_menu)

def place_bottom_right():
    root.update_idletasks()
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()
    w = root.winfo_width()
    h = root.winfo_height()
    root.geometry(f"+{sw - w - 12}+{sh - h - 48}")

def refresh():
    lbl.config(text=format_yigen_clock())
    place_bottom_right()

def tick():
    refresh()
    root.after(1000, tick)

tick()
root.mainloop()

def enforce_topmost():
    root.attributes("-topmost", True)
    root.lift()

def show_menu(event):
    try:
        menu.tk_popup(event.x_root, event.y_root)
    finally:
        menu.grab_release()
        root.after(50, enforce_topmost)

def place_bottom_right():
    root.update_idletasks()
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()
    w = root.winfo_width()
    h = root.winfo_height()
    root.geometry(f"+{sw - w - 12}+{sh - h - 48}")
    enforce_topmost()

def refresh():
    lbl.config(text=format_yigen_clock())
    place_bottom_right()

def tick():
    refresh()
    root.after(1000, tick)

root.after(200, enforce_topmost)
tick()
root.mainloop()