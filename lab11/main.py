import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

# 1. Посещения библиотеки: линия с точкой на каждый день.
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(days, visitors, marker="o")
ax.set_title("Посещения библиотеки за неделю")
ax.set_xlabel("День недели")
ax.set_ylabel("Посетители, чел.")
ax.set_axisbelow(True)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(charts / "01_library.png", dpi=150)
plt.close(fig)

# 2. Факультативы: подписываем число студентов над каждым столбцом.
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.bar(courses, students)
ax.bar_label(bars, padding=3)
ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)
fig.tight_layout()
fig.savefig(charts / "02_courses.png", dpi=150)
plt.close(fig)

# 3. Время на дорогу: делим значения на шесть интервалов.
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(travel_minutes, bins=6)
ax.set_title("Время на дорогу до университета")
ax.set_xlabel("Время, мин")
ax.set_ylabel("Число студентов")
ax.set_axisbelow(True)
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
fig.savefig(charts / "03_travel_time.png", dpi=150)
plt.close(fig)

# 4. Подготовка и тест: каждая точка показывает часы и баллы.
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(study_hours, test_score, s=70, alpha=0.7)
ax.set_title("Подготовка и результат теста")
ax.set_xlabel("Подготовка, часы")
ax.set_ylabel("Баллы")
fig.tight_layout()
fig.savefig(charts / "04_study_score.png", dpi=150)
plt.close(fig)

# 5. Повторяем первые два графика рядом на одной фигуре.
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].plot(days, visitors, marker="o", color="#21738a", linewidth=2)
axes[0].set_title("Посещения библиотеки за неделю")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].set_axisbelow(True)
axes[0].grid(alpha=0.3)

bars = axes[1].bar(courses, students, color="#21738a")
axes[1].bar_label(bars, padding=3)
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].set_ylim(0, 40)

fig.suptitle("Данные студенческого кампуса")
fig.tight_layout()
fig.savefig(charts / "05_two_panels.png", dpi=150)
plt.close(fig)

# 6. Записываем по одному выводу для первых четырёх графиков.
conclusions = """1. В пятницу библиотеку посетили 76 человек — больше, чем в любой другой день недели. В воскресенье было меньше всего посетителей — 18.
2. На Python записались 34 студента, а на дизайн — 17. Python выбрали ровно вдвое чаще.
3. Самый частый интервал времени на дорогу — примерно от 15,3 до 22,7 минуты. В него попали 9 из 30 студентов.
4. В этих данных с увеличением времени подготовки баллы растут. При 1 часе результат составил 42 балла, а при 6 часах — 81 балл .
"""
Path("conclusions.txt").write_text(conclusions, encoding="utf-8")
