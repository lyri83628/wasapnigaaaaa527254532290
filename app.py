import streamlit as st

st.set_page_config(
    page_title="новый год короч ",
    page_icon="🎅",
    layout="centered"
)

st.title("с новым годом короч")
st.write("шо то типо открытка на новый год шоб поздравить кого нибудь быстро")

col1, col2 = st.columns([1, 1.5])

with col1:
    st.image(
        "https://content2.rozetka.com.ua/goods/images/big/686842033.jpg",
        caption="йолка тип красивая",
        use_container_width=True
    )

with col2:
    name = st.text_input("кого поздравляем:", placeholder="напиши имя ")

    style = st.selectbox(
        "выбери вайб поздравления:",
        ["веселое", "дружеское", "сказочное"]
    )

    character = st.radio(
        "кто базарит:",
        ["дед мороз ", "снеговик ", "олень "],
        horizontal=True
    )

    wishes_count = st.slider("скока пожеланий накинуть:", min_value=1, max_value=4, value=2)
    extra_wish = st.checkbox("докинуть секретный бонус ")

st.divider()

if st.button("получите разпишитесь", type="primary", use_container_width=True):
    st.snow()
    
    recipient = name.strip() if name.strip() else "додстер"
    
    if "веселое" in style:
        intro = f"даров африканец **{recipient} идем жрать оливье и мандарины, новый год уже тут"
    elif "дружеское" in style:
        intro = f"васап май нига {recipient}** с нг шо б ты дома сидел и больше не выходил из него"
    else:
        intro = f"короч **{recipient}** пусть в новом году случится какой нибудь жесткий мэджик и сбудутся все мечты!"

    all_wishes = [
        "настроения",
        "здоровья",
        "шоб бабки были",
        "шоб рядом были ток норм люди"
    ]
    selected_wishes = "\n".join([f"- {w}" for w in all_wishes[:wishes_count]])

    st.success(f"### открытка от: {character}")
    st.markdown(f"""
    {intro}
    
    **че желаем в новом году:**
    {selected_wishes}
    """)

    if extra_wish:
        st.info("**секретка:** шоб удача тащила тебя весь год во всех играх и шоб ты не видел света белого")