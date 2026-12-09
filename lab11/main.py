import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("lab11/charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]


def plot_library(ax):
    ax.plot(days, visitors, marker="o")
    ax.set_title("Посещения библиотеки за неделю")
    ax.set_xlabel("День недели")
    ax.set_ylabel("Посетители, чел.")
    ax.grid(True)


def plot_courses(ax):
    bars = ax.bar(courses, students)
    ax.bar_label(bars, padding=3)
    ax.set_title("Запись на факультативы")
    ax.set_xlabel("Факультатив")
    ax.set_ylabel("Студенты, чел.")
    ax.set_ylim(0, 40)


def save_chart(fig, filename):
    fig.tight_layout()
    fig.savefig(charts / filename, dpi=150)
    plt.close(fig)


fig, ax = plt.subplots()
plot_library(ax)
save_chart(fig, "01_library.png")

fig, ax = plt.subplots()
plot_courses(ax)
save_chart(fig, "02_courses.png")

fig, ax = plt.subplots()
ax.hist(travel_minutes, bins=6, edgecolor="black")
ax.set_title("Время на дорогу до университета")
ax.set_xlabel("Время, мин")
ax.set_ylabel("Число студентов")
ax.set_axisbelow(True)
ax.grid(axis="y")
save_chart(fig, "03_travel_time.png")

fig, ax = plt.subplots()
ax.scatter(study_hours, test_score, s=70, alpha=0.7)
ax.set_title("Подготовка и результат теста")
ax.set_xlabel("Подготовка, часы")
ax.set_ylabel("Баллы")
save_chart(fig, "04_study_score.png")


fig, axes = plt.subplots(1, 2, figsize=(12, 4))
plot_library(axes[0])
plot_courses(axes[1])
fig.suptitle("Данные студенческого кампуса")
save_chart(fig, "05_two_panels.png")/