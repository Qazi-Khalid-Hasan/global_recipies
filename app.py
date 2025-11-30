import streamlit as st

st.set_page_config(page_title="Global Recipe Finder", page_icon="🍳")

st.title("🌍 Global Recipe Finder")
st.write("Enter the ingredients you have, and I'll suggest recipes from around the world!")

# Global recipe database
recipes = {
    # Bangladesh / India
    "Chicken Biryani (Bangladesh/India)": {
        "ingredients": ["chicken", "rice", "onion", "garlic", "ginger", "spices", "yogurt"],
        "instructions": "Cook chicken with spices. Parboil rice. Layer rice + chicken. Steam for 20 minutes."
    },
    "Dal Tadka (India)": {
        "ingredients": ["lentils", "garlic", "onion", "tomato", "turmeric", "oil"],
        "instructions": "Boil lentils. Fry onion, garlic, tomato, spices. Mix with dal."
    },

    # China
    "Chicken Fried Rice (China)": {
        "ingredients": ["rice", "chicken", "egg", "soy sauce", "vegetables", "oil"],
        "instructions": "Stir-fry chicken, veggies, egg. Add rice + soy sauce. Mix well."
    },
    "Chow Mein (China)": {
        "ingredients": ["noodles", "soy sauce", "vegetables", "garlic", "chicken"],
        "instructions": "Boil noodles. Stir-fry chicken, veggies, garlic. Add noodles + sauce."
    },

    # Italy
    "Spaghetti Aglio e Olio (Italy)": {
        "ingredients": ["spaghetti", "garlic", "olive oil", "chili flakes", "salt"],
        "instructions": "Boil spaghetti. Fry garlic in olive oil. Mix everything together."
    },
    "Margherita Pizza (Italy)": {
        "ingredients": ["flour", "yeast", "tomato", "cheese", "olive oil"],
        "instructions": "Make dough. Add tomato + cheese. Bake until golden."
    },

    # Japan
    "Egg Fried Udon (Japan)": {
        "ingredients": ["udon", "egg", "soy sauce", "garlic", "vegetables"],
        "instructions": "Stir-fry veggies, garlic, egg. Add udon + soy sauce."
    },
    "Teriyaki Chicken (Japan)": {
        "ingredients": ["chicken", "soy sauce", "sugar", "garlic", "ginger"],
        "instructions": "Cook chicken. Add sauce mix. Reduce until sticky."
    },

    # Middle East
    "Hummus (Middle East)": {
        "ingredients": ["chickpeas", "garlic", "lemon", "olive oil", "salt"],
        "instructions": "Blend everything into smooth paste."
    },
    "Chicken Shawarma (Middle East)": {
        "ingredients": ["chicken", "yogurt", "garlic", "spices", "oil"],
        "instructions": "Marinate chicken. Grill or fry. Serve with bread."
    },

    # Mexico
    "Chicken Tacos (Mexico)": {
        "ingredients": ["tortilla", "chicken", "onion", "spices", "tomato"],
        "instructions": "Cook chicken with spices. Fill tortillas. Add toppings."
    },
    "Guacamole (Mexico)": {
        "ingredients": ["avocado", "onion", "tomato", "salt", "lemon"],
        "instructions": "Mash avocado. Mix all ingredients."
    },

    # USA / Canada
    "Pancakes (USA/Canada)": {
        "ingredients": ["flour", "milk", "egg", "sugar", "oil"],
        "instructions": "Mix ingredients into batter. Fry on pan."
    },
    "Grilled Cheese Sandwich (USA/Canada)": {
        "ingredients": ["bread", "cheese", "butter"],
        "instructions": "Butter bread. Add cheese. Toast until melted."
    },

    # Thailand
    "Pad Thai (Thailand)": {
        "ingredients": ["rice noodles", "egg", "soy sauce", "garlic", "vegetables"],
        "instructions": "Soak noodles. Stir-fry ingredients. Add sauce + noodles."
    },

    # France
    "French Toast (France)": {
        "ingredients": ["bread", "egg", "milk", "sugar"],
        "instructions": "Dip bread in egg-milk mix. Fry until golden."
    },

    # General quick foods
    "Omelette": {
        "ingredients": ["egg", "salt", "oil", "onion"],
        "instructions": "Beat eggs. Add salt & onion. Fry."
    },
    "Fried Rice": {
        "ingredients": ["rice", "egg", "soy sauce", "oil", "vegetables"],
        "instructions": "Fry vegetables. Add egg, rice, soy sauce. Stir and serve."
    }
}

# User input
user_input = st.text_input("Ingredients you have (comma separated):", "")

if st.button("Find Recipes"):
    if user_input.strip() == "":
        st.warning("Please enter at least one ingredient.")
    else:
        user_ingredients = [i.strip().lower() for i in user_input.split(",")]

        found_recipes = []

        for name, data in recipes.items():
            recipe_ingredients = data["ingredients"]

            # Check how many items match
            partial_match = sum([1 for item in recipe_ingredients if item in user_ingredients])

            if partial_match > 0:
                found_recipes.append((name, partial_match, data))

        # Sort by best match
        found_recipes.sort(key=lambda x: x[1], reverse=True)

        st.subheader("🍽️ Recipe Suggestions")

        if len(found_recipes) == 0:
            st.error("No matching recipes found. Try adding more ingredients.")
        else:
            for recipe in found_recipes:
                name, score, data = recipe
                st.markdown(f"### ⭐ {name}")
                st.markdown(f"**Ingredients needed:** {', '.join(data['ingredients'])}")
                st.markdown(f"**Instructions:** {data['instructions']}")
                st.markdown("---")
