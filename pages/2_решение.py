import streamlit as st
from database import get_task, save_result, check_answer

st.set_page_config(
    page_title="NEXUS — Решение",
    page_icon="N",
    layout="wide"
)

st.title("NEXUS")
st.subheader("Решение задания")

part = st.session_state.get("part", "Часть 1")
task = st.session_state.get("task", "Не выбрано")
prototype = st.session_state.get("prototype", "Не выбрано")

task_id = st.session_state.get("task_id")

if task_id is not None:
    task_data = get_task(task_id)
else:
    task_data = None

if task_data is None:
    st.error("Задание не найдено в базе данных.")
    st.stop()

st.write(f"**Раздел:** {part}")
st.write(f"**Тема:** {task}")
st.write(f"**Прототип:** {prototype}")

st.divider()

st.header("Условие задания")

st.info(task_data["condition"])

answer = st.text_input("Введите свой ответ:")

if st.button("Проверить ответ", type="primary"):
    if answer.strip():
        correct = check_answer(answer, task_data["answer"])

        save_result(task_id, answer, correct)

        if correct:
            st.success("Правильно! Отличная работа.")
        else:
            st.error("Ответ неверный. Попробуй ещё раз.")
    else:
        st.warning("Сначала введи ответ.")

if st.button("Показать решение"):
    st.info(task_data["solution"])