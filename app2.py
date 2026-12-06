import streamlit as st
from database import get_task_by_selection

from database import init_db, get_connection, get_tasks
init_db()

st.set_page_config(
    page_title="NEXUS",
    page_icon="N",
    layout="wide"
)

st.title("NEXUS")
st.subheader("Тренажёр подготовки к ОГЭ по математике")
st.write("Добро пожаловать!")

st.divider()

st.header("Тренажёр ОГЭ")

part = st.radio(
    "Выберите часть экзамена:",
    ["Часть 1", "Часть 2"],
    horizontal=True
)

if part == "Часть 1":

    tasks = [
        "Практическая задача: расчеты по условию",
        "Практическая задача: применение формул",
        "Практическая задача: анализ данных",
        "Практическая задача: вычисления",
        "Практическая задача: работа с таблицами",
        "Числа и вычисления",
        "Числовая прямая и координаты",
        "Уравнения и неравенства",
        "Текстовые задачи",
        "Функции и их графики",
        "Геометрические задачи на вычисления",
        "Геометрические доказательства",
        "Геометрические задачи повышенной сложности"
    ]

else:

    tasks = [
        "Уравнения и неравенства",
        "Текстовые задачи",
        "Функции и их графики",
        "Геометрические задачи на вычисления",
        "Геометрические доказательства",
        "Геометрические задачи повышенной сложности"
    ]

task = st.selectbox(
    "Выберите задание:",
    tasks
)

prototypes = {
    task_name: [
        f"Прототип {i}" for i in range(1, 17)
    ]
    for task_name in tasks
}

st.divider()

st.subheader(task)

available_prototypes = prototypes[task]

prototype = st.selectbox(
    "Выберите прототип:",
    available_prototypes
)

if st.button("Перейти к заданию →", type="primary"):

    selected_task = get_task_by_selection(
        part, task, prototype
    )

    if selected_task is None:
        st.error("Задание не найдено в базе данных.")
        st.stop()

    st.session_state["part"] = part
    st.session_state["task"] = task
    st.session_state["prototype"] = prototype
    st.session_state["task_id"] = selected_task["id"]

    st.switch_page("pages/2_Решение.py")