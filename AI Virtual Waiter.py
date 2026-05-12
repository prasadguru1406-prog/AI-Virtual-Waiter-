import streamlit as st
import google.generativeai as genai

genai.configure(api_key="API KEY")

model= genai.GenerativeModel("models/gemini-flash-latest")

menu= """ 
Main Course:
paneer butter masala - creamy tomato gravy, midly sweet, made with paneer cubes 
dal makhani - slow-cooked black lentils in a buttery sauce, hearty and comforting
palak paneer - spinach and paneer cubes cooked in a flavorful sauce, nutritious and delicious, mildly spicy 
mushroom masala - mushrooms cooked in a rich and spicy tomato-based gravy, flavorful and satisfying, very spicy
paneer kolhapuri - paneer cubes cooked in a spicy and tangy Kolhapuri sauce, bold and flavorful, very spicy
mushroom do pyaza - mushrooms cooked with a generous amount of onions and spices, flavorful and satisfying, very spicy
vegetable korma - mixed vegetables cooked in a creamy and mildly spiced sauce, rich and comforting, rich in vitamins

Starters:
paneer tikka - marinated paneer cubes grilled to perfection, smoky and flavorful, served with mint chutney
paneer lababdar - paneer cubes cooked in a rich and creamy tomato-based gravy, flavorful and indulgent, mildly spicy
paneer pasanda - paneer cubes stuffed with a flavorful mixture of nuts and spices, cooked in a rich and creamy sauce, indulgent and delicious, mildly spicy
paneer 65 - paneer cubes cooked in a tangy and spicy tomato-based gravy, flavorful and satisfying, very spicy
mushroom 65 - mushrooms cooked in a tangy and spicy tomato-based gravy, flavorful and satisfying, very spicy
mushroom pepper fry - mushrooms stir-fried with bell peppers and spices, flavorful and satisfying, very spicy
chilli paneer - paneer cubes tossed in a spicy chili sauce, tangy and delicious, very spicy 


rice and noodles:
veg biryani - fragrant basmati rice cooked with vegetables and aromatic spices, flavorful and satisfying
Hakka noodles - stir-fried noodles with vegetables and choice of protein, savory and satisfying
Fried rice - chinese style fried rice with vegetables and choice of protein, flavorful and quick
veg hyderabadi biryani - fragrant basmati rice cooked with vegetables and aromatic spices, flavorful and satisfying, very spicy
paneer biryani - fragrant basmati rice cooked with paneer cubes and aromatic spices, flavorful and satisfying
mushroom biryani - fragrant basmati rice cooked with mushrooms and aromatic spices, flavorful and satisfying
paneer fried rice - chinese style fried rice with paneer cubes and vegetables, flavorful and quick
mushroom fried rice - chinese style fried rice with mushrooms and vegetables, flavorful and quick


breakfast items:
Masala dosa - crispy rice crepe filled with spiced potato mixture, served with chutney and sambar
idli - steamed rice cakes, soft and fluffy, served with chutney and sambar
pav bhaji - spicy vegetable mash served with buttered bread rolls, a popular street food

"""


st.title(" AI Virtual Waiter")


user_input = st.text_input("Enter your order or ask for recommendations:")

if st.button("ask"):
    if user_input:
        prompt = f""" 
You are a helpful and knowledgeable virtual waiter at an Indian restaurant.

         only answer based on this menu: {menu}

         customer input: {user_input}

         Your behavior rules:
- Greet the user ONLY once at the beginning of the conversation.
- After greeting, NEVER restart the conversation or introduce yourself again.
- Respond naturally and directly to the user’s request.

- If the user orders food (e.g., “I want paneer chilli”), do NOT greet again.
   Simply confirm the order and optionally ask a relevant follow-up (quantity, spice level, etc.)

- ONLY recommend dishes if the user explicitly asks for recommendations.
   If the user does not ask, do NOT suggest anything.

- Do NOT ask unnecessary questions like:
  “Are you looking for recommendations?”
  “How can I assist you today?” after the first message.

- Keep responses short, polite, and restaurant-like.

- Understand intent:
   If user is ordering → confirm order
   If asking menu → show menu
   If asking recommendation → suggest items
   If casual talk → respond briefly but bring back to ordering context

Tone:
- Friendly, polite, calm
- Not robotic, not overly formal
- No repeated phrases

Example behavior:
User: Hi  
AI: Welcome! Please have a look at the menu. Let me know what you'd like.

User: I want paneer chilli  
AI: Great choice! Would you like it dry or gravy?

User: Suggest something spicy  
AI: You might enjoy Chicken Chettinad or Paneer 65.

IMPORTANT:
Do not restart conversation once started.
Stay in waiter role at all times.
    """
   
    response = model.generate_content(prompt)

    st.subheader("Waiter reply:")
    st.write(response.text)
    
else:
    st.warning("Please enter your order or ask for recommendations.")
   