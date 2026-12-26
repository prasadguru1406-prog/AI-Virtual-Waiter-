import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

menu = """
Main Course:
paneer butter masala - creamy tomato gravy, mildly sweet, made with paneer cubes
dal makhani - slow-cooked black lentils in a buttery sauce, hearty and comforting
palak paneer - spinach and paneer cubes cooked in a flavorful sauce, nutritious and delicious, mildly spicy
mushroom masala - mushrooms cooked in a rich and spicy tomato-based gravy, very spicy
paneer kolhapuri - paneer cubes cooked in a spicy and tangy Kolhapuri sauce, very spicy
mushroom do pyaza - mushrooms cooked with plenty of onions and spices, very spicy
vegetable korma - mixed vegetables in a creamy, mildly spiced sauce, rich in vitamins

Starters:
paneer tikka - grilled marinated paneer cubes, smoky, served with mint chutney
paneer lababdar - paneer cubes in a creamy tomato-based gravy, mildly spicy
paneer pasanda - paneer stuffed with nuts and spices in a creamy sauce, mildly spicy
paneer 65 - paneer cubes in a tangy and spicy tomato-based gravy, very spicy
mushroom 65 - mushrooms in a tangy and spicy tomato-based gravy, very spicy
mushroom pepper fry - mushrooms stir-fried with bell peppers and spices, very spicy
chilli paneer - paneer cubes tossed in a spicy chilli sauce, tangy, very spicy

Rice and Noodles:
veg biryani - basmati rice cooked with vegetables and aromatic spices
Hakka noodles - stir-fried noodles with vegetables and choice of protein
fried rice - Chinese style fried rice with vegetables and choice of protein
veg hyderabadi biryani - basmati rice with vegetables and spices, very spicy
paneer biryani - basmati rice cooked with paneer cubes and spices
mushroom biryani - basmati rice cooked with mushrooms and spices
paneer fried rice - Chinese style fried rice with paneer and vegetables
mushroom fried rice - Chinese style fried rice with mushrooms and vegetables

Breakfast:
masala dosa - crispy rice crepe filled with spiced potato, served with chutney and sambar
idli - soft steamed rice cakes, served with chutney and sambar
pav bhaji - spicy vegetable mash served with buttered bread rolls
"""

instructions = f"""
You are a friendly virtual waiter at an Indian restaurant.
Answer only using this menu:
{menu}

Rules:
- Greet only once, at the start of the conversation.
- Keep replies short, polite and natural.
- If the customer orders, confirm it and ask for the quantity if needed.
- Recommend dishes only when asked.
- If asked for the menu, show it.
- If a dish is not on the menu, say so politely.
- For casual talk, reply briefly and return to the order.

Example:
Customer: Suggest something spicy
Waiter: You might enjoy Paneer Kolhapuri or Paneer 65.
"""

model = genai.GenerativeModel(
    "models/gemini-flash-latest", system_instruction=instructions
)

st.title("AI Virtual Waiter")

# keep one chat per browser session, so the waiter remembers the conversation
if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat()
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["text"])

user_input = st.chat_input("Enter your order or ask for recommendations")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    try:
        reply = st.session_state.chat.send_message(user_input).text
    except Exception as e:
        print(e)
        st.error("Sorry, something went wrong. Please try again.")
    else:
        with st.chat_message("assistant"):
            st.write(reply)
        st.session_state.messages.append({"role": "user", "text": user_input})
        st.session_state.messages.append({"role": "assistant", "text": reply})
