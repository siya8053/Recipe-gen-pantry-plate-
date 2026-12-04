import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "recipes.db")

# Map plurals, Hindi/regional names and variants to one canonical name
ALIASES = {
       "potatoes": "potato", "aloo": "potato",
    "tomatoes": "tomato",
    "onions": "onion", "pyaz": "onion",
    "eggs": "egg", "anda": "egg",
    "mushrooms": "mushroom",
    "brocolli": "broccoli", "broccolis": "broccoli",
    "spinach leaves": "spinach", "palak": "spinach",
    "yogurt": "curd", "dahi": "curd", "yoghurt": "curd",
    "paneer cubes": "paneer", "cottage cheese": "paneer",
    "noodle": "noodles", "maggi": "noodles",
    "pastas": "pasta", "macaroni": "pasta", "spaghetti": "pasta",
    "chawal": "rice", "rices": "rice",
    "lentils": "dal", "daal": "dal", "dals": "dal",
    "chickpea": "chickpeas", "chana": "chickpeas",
    "peppers": "capsicum", "bell pepper": "capsicum",
    "carrots": "carrot", "peas": "peas", "matar": "peas",
    "chicken breast": "chicken",
    "tofus": "tofu", "bread slices": "bread",
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS recipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    description TEXT,
    diet TEXT NOT NULL,            -- 'veg' or 'non-veg'
    healthy INTEGER NOT NULL,      -- 1 or 0
    minutes INTEGER,
    calories INTEGER
);
CREATE TABLE IF NOT EXISTS recipe_ingredients (
    recipe_id INTEGER NOT NULL REFERENCES recipes(id),
    ingredient TEXT NOT NULL,      -- canonical lowercase name, e.g. 'potato'
    amount TEXT NOT NULL,          -- amount for ONE person
    is_staple INTEGER NOT NULL DEFAULT 0,  -- 1 = salt, oil, spices etc.
    PRIMARY KEY (recipe_id, ingredient)
);
CREATE TABLE IF NOT EXISTS steps (
    recipe_id INTEGER NOT NULL REFERENCES recipes(id),
    step_no INTEGER NOT NULL,
    text TEXT NOT NULL,
    PRIMARY KEY (recipe_id, step_no)
);
"""

# Starter recipes. Add more in the same format, then restart the app.
RECIPES = [
    # ---------- POTATO ----------
    {"name": "Aloo Jeera", "description": "Cumin potatoes cooked in one pan. Goes with roti or rice.",
     "diet": "veg", "healthy": 1, "minutes": 25, "calories": 230,
     "ingredients": [("potato", "2 small (about 200 g)", 0), ("oil", "1 tbsp", 1), ("cumin seeds", "1/2 tsp", 1),
                     ("turmeric", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Cube the peeled potatoes small.",
               "Heat oil, add cumin seeds and wait until they sizzle.",
               "Add potatoes, turmeric, salt and 3 tbsp water. Cover and cook on low-medium for 12 to 15 minutes.",
               "Uncover and fry 3 minutes until golden."]},
    {"name": "Potato Chaat", "description": "Tangy no-fuss potato snack with chaat masala.",
     "diet": "veg", "healthy": 1, "minutes": 25, "calories": 180,
     "ingredients": [("potato", "1 medium", 0), ("lemon", "1/2", 0), ("chaat masala", "1/2 tsp", 1),
                     ("black pepper", "pinch", 1), ("salt", "pinch", 1)],
     "steps": ["Boil the potato in its skin for about 15 minutes. Cool, peel and cube.",
               "Add chaat masala, pepper and salt, and toss.",
               "Squeeze lemon over the top and serve."]},
    {"name": "Aloo Matar", "description": "Potato and green peas in a light tomato-onion gravy.",
     "diet": "veg", "healthy": 1, "minutes": 30, "calories": 290,
     "ingredients": [("potato", "1 medium", 0), ("peas", "1/3 cup", 0), ("onion", "1 small", 0), ("tomato", "1 small", 0),
                     ("oil", "1 tbsp", 1), ("cumin seeds", "1/2 tsp", 1), ("turmeric", "1/4 tsp", 1),
                     ("chilli powder", "1/2 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Heat oil, add cumin seeds, then the chopped onion. Cook until soft.",
               "Add tomato, turmeric, chilli powder and salt. Cook until mushy.",
               "Add diced potato, peas and 1/2 cup water. Cover and simmer 12 to 15 minutes.",
               "Serve with roti or rice."]},
    {"name": "Aloo Paratha", "description": "Whole wheat flatbread stuffed with spiced mashed potato.",
     "diet": "veg", "healthy": 0, "minutes": 35, "calories": 370,
     "ingredients": [("potato", "1 medium", 0), ("wheat flour", "1/2 cup", 0), ("green chilli", "1", 0),
                     ("coriander", "1 tbsp", 0), ("ghee", "1 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Boil and mash the potato. Mix with chopped chilli, coriander and salt.",
               "Knead the flour with water into a soft dough. Rest 10 minutes.",
               "Roll a ball of dough, add a spoon of filling, seal and roll flat.",
               "Cook on a hot tawa with a little ghee until spotted on both sides."]},

    # ---------- PANEER ----------
    {"name": "Paneer Bhurji", "description": "Crumbled paneer with onion, tomato and spices.",
     "diet": "veg", "healthy": 1, "minutes": 15, "calories": 280,
     "ingredients": [("paneer", "100 g", 0), ("onion", "1/4 small", 0), ("tomato", "1/2 small", 0),
                     ("green chilli", "1", 0), ("oil", "1 tsp", 1), ("turmeric", "1/4 tsp", 1),
                     ("chilli powder", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Sauté chopped onion and chilli in oil until soft.",
               "Add tomato, turmeric, chilli powder and salt. Cook until mushy.",
               "Crumble in the paneer and cook 3 to 4 minutes. Serve with roti."]},
    {"name": "Matar Paneer", "description": "Paneer and green peas in a mild tomato-onion gravy.",
     "diet": "veg", "healthy": 1, "minutes": 25, "calories": 340,
     "ingredients": [("paneer", "100 g", 0), ("peas", "1/3 cup", 0), ("onion", "1 small", 0), ("tomato", "1 small", 0),
                     ("oil", "1 tbsp", 1), ("cumin seeds", "1/4 tsp", 1), ("garam masala", "1/4 tsp", 1),
                     ("turmeric", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Heat oil and add cumin seeds, then onion. Cook until golden.",
               "Add tomato, turmeric, garam masala and salt. Cook until thick.",
               "Add peas and 1/2 cup water, simmer 5 minutes. Add paneer cubes and cook 3 more minutes."]},
    {"name": "Paneer Paratha", "description": "Flatbread stuffed with spiced grated paneer.",
     "diet": "veg", "healthy": 1, "minutes": 30, "calories": 350,
     "ingredients": [("paneer", "80 g, grated", 0), ("wheat flour", "1/2 cup", 0), ("coriander", "1 tbsp", 0),
                     ("green chilli", "1", 0), ("ghee", "1 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Mix grated paneer with chopped coriander, chilli and salt.",
               "Knead flour with water into a soft dough. Rest 10 minutes.",
               "Stuff a ball of dough with the paneer mix, seal and roll flat.",
               "Cook on a hot tawa with ghee until golden on both sides."]},
    {"name": "Paneer Tikka Bowl", "description": "Spiced yogurt-marinated paneer with onion, pan-roasted, over rice.",
     "diet": "veg", "healthy": 1, "minutes": 35, "calories": 460,
     "ingredients": [("paneer", "100 g", 0), ("curd", "2 tbsp", 0), ("capsicum", "1/2", 0), ("onion", "1/2 small", 0),
                     ("rice", "1/2 cup cooked", 0), ("chilli powder", "1/2 tsp", 1), ("garam masala", "1/4 tsp", 1),
                     ("ginger garlic paste", "1/2 tsp", 1), ("oil", "1 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Mix curd with spices and salt. Add paneer, capsicum and onion. Marinate 20 minutes.",
               "Heat oil in a pan and cook the paneer and veggies on medium-high until charred.",
               "Serve over the cooked rice."]},

    # ---------- TOFU ----------
    {"name": "Tofu Bhurji", "description": "Scrambled tofu with onion, tomato and turmeric. Looks and tastes like egg bhurji.",
     "diet": "veg", "healthy": 1, "minutes": 15, "calories": 230,
     "ingredients": [("tofu", "150 g, firm", 0), ("onion", "1/4 small", 0), ("tomato", "1/2 small", 0),
                     ("capsicum", "1/4", 0), ("oil", "1 tsp", 1), ("turmeric", "1/4 tsp", 1),
                     ("chilli powder", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Crumble the tofu with your hands into small pieces.",
               "Sauté onion and capsicum in oil for 3 minutes.",
               "Add tomato, turmeric, chilli powder and salt. Cook 2 minutes.",
               "Add the tofu and stir-fry 5 minutes until hot and slightly golden."]},
    {"name": "Soy Garlic Tofu Stir-fry", "description": "Crispy tofu and capsicum in a quick soy-garlic sauce.",
     "diet": "veg", "healthy": 1, "minutes": 20, "calories": 260,
     "ingredients": [("tofu", "150 g, firm", 0), ("capsicum", "1/2", 0), ("spring onion", "1", 0),
                     ("soy sauce", "1 tbsp", 1), ("garlic", "2 cloves", 1), ("oil", "1 tbsp", 1), ("pepper", "pinch", 1)],
     "steps": ["Pat the tofu dry, cube it and fry in oil until golden on all sides. Set aside.",
               "In the same pan, sauté garlic and capsicum for 2 minutes.",
               "Add the tofu back, soy sauce and pepper. Toss 1 minute and garnish with spring onion."]},
    {"name": "Tofu Curry", "description": "Tofu simmered in a spiced tomato-onion gravy.",
     "diet": "veg", "healthy": 1, "minutes": 30, "calories": 300,
     "ingredients": [("tofu", "150 g, firm", 0), ("onion", "1 small", 0), ("tomato", "1 medium", 0),
                     ("oil", "1 tbsp", 1), ("cumin seeds", "1/2 tsp", 1), ("turmeric", "1/4 tsp", 1),
                     ("garam masala", "1/2 tsp", 1), ("chilli powder", "1/2 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Cube the tofu and fry in oil until golden. Set aside.",
               "In the same oil, add cumin seeds, then chopped onion. Cook until soft.",
               "Add tomato and spices. Cook until mushy, then add 1/2 cup water.",
               "Add the tofu and simmer 5 minutes. Serve with roti or rice."]},

    # ---------- MUSHROOM ----------
    {"name": "Mushroom Masala Dry", "description": "Spiced sautéed mushrooms with onion. Great with roti.",
     "diet": "veg", "healthy": 1, "minutes": 20, "calories": 190,
     "ingredients": [("mushroom", "150 g", 0), ("onion", "1 small", 0), ("tomato", "1/2 small", 0),
                     ("oil", "1 tbsp", 1), ("cumin seeds", "1/4 tsp", 1), ("garam masala", "1/2 tsp", 1),
                     ("chilli powder", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Wipe the mushrooms and slice them.",
               "Heat oil, add cumin seeds and chopped onion. Cook until golden.",
               "Add tomato and spices, cook 2 minutes. Add mushrooms and salt.",
               "Cook uncovered on medium-high until the water dries, about 8 minutes."]},
    {"name": "Garlic Mushroom Toast", "description": "Buttery garlic mushrooms on toasted bread. Ready in 15 minutes.",
     "diet": "veg", "healthy": 0, "minutes": 15, "calories": 320,
     "ingredients": [("mushroom", "100 g", 0), ("bread", "2 slices", 0), ("butter", "1 tbsp", 1),
                     ("garlic", "2 cloves", 1), ("pepper", "pinch", 1), ("salt", "pinch", 1)],
     "steps": ["Slice the mushrooms. Chop the garlic.",
               "Melt butter, add garlic and mushrooms. Cook 6 to 7 minutes until golden.",
               "Season with salt and pepper. Toast the bread and spoon the mushrooms on top."]},
    {"name": "Mushroom Pasta", "description": "Creamy garlic-butter pasta with mushrooms.",
     "diet": "veg", "healthy": 0, "minutes": 25, "calories": 430,
     "ingredients": [("pasta", "80 g", 0), ("mushroom", "100 g", 0), ("milk", "1/2 cup", 0),
                     ("butter", "1 tbsp", 1), ("garlic", "2 cloves", 1), ("pepper", "pinch", 1), ("salt", "to taste", 1)],
     "steps": ["Boil the pasta in salted water until soft. Drain, keep a little water.",
               "Melt butter, add garlic and sliced mushrooms. Cook until browned.",
               "Pour in milk and simmer 2 minutes. Add pasta, pepper and salt, toss."]},

    # ---------- BROCCOLI ----------
    {"name": "Garlic Broccoli Stir-fry", "description": "Quick garlicky broccoli in soy sauce.",
     "diet": "veg", "healthy": 1, "minutes": 12, "calories": 120,
     "ingredients": [("broccoli", "1 small head", 0), ("garlic", "2 cloves", 1), ("oil", "1 tbsp", 1),
                     ("soy sauce", "1 tsp", 1), ("pepper", "pinch", 1), ("salt", "pinch", 1)],
     "steps": ["Cut broccoli into small florets and blanch in hot water for 2 minutes. Drain.",
               "Heat oil, sauté chopped garlic for 30 seconds.",
               "Add broccoli, soy sauce, pepper and salt. Stir-fry 3 minutes and serve."]},
    {"name": "Broccoli Egg Scramble", "description": "Eggs scrambled with broccoli and onion. High protein.",
     "diet": "non-veg", "healthy": 1, "minutes": 15, "calories": 260,
     "ingredients": [("egg", "2", 0), ("broccoli", "1/2 cup florets", 0), ("onion", "2 tbsp, chopped", 0),
                     ("butter", "1 tsp", 1), ("pepper", "pinch", 1), ("salt", "to taste", 1)],
     "steps": ["Boil broccoli florets in water for 3 minutes. Drain.",
               "Melt butter, sauté onion for 2 minutes. Add broccoli.",
               "Pour in beaten eggs with salt and pepper. Stir gently until just set."]},
    {"name": "Broccoli Fried Rice", "description": "Fried rice with broccoli, egg and soy sauce.",
     "diet": "non-veg", "healthy": 0, "minutes": 15, "calories": 400,
     "ingredients": [("rice", "1 cup cooked (cold is best)", 0), ("egg", "1", 0), ("broccoli", "1/2 cup florets", 0),
                     ("spring onion", "1", 0), ("oil", "1 tbsp", 1), ("soy sauce", "1 tbsp", 1), ("pepper", "pinch", 1)],
     "steps": ["Scramble the egg in a hot pan and set aside.",
               "Stir-fry broccoli and spring onion in oil for 3 minutes.",
               "Add cold rice, soy sauce and pepper. Toss on high heat 3 minutes.",
               "Fold the egg back in and serve."]},

    # ---------- CURD ----------
    {"name": "Curd Rice", "description": "Cooling South Indian yogurt rice with tempered mustard seeds.",
     "diet": "veg", "healthy": 1, "minutes": 10, "calories": 260,
     "ingredients": [("rice", "1 cup cooked", 0), ("curd", "1/2 cup", 0), ("milk", "2 tbsp", 0),
                     ("mustard seeds", "1/2 tsp", 1), ("oil", "1 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Mash the warm rice lightly. Mix in curd, milk and salt.",
               "Heat oil, add mustard seeds and let them splutter. Pour over the rice.",
               "Serve cold or at room temperature."]},
    {"name": "Cucumber Raita", "description": "Cool yogurt side dish to go with rice, paratha or biryani.",
     "diet": "veg", "healthy": 1, "minutes": 5, "calories": 90,
     "ingredients": [("curd", "1/2 cup", 0), ("cucumber", "1/4", 0), ("cumin seeds", "pinch, roasted", 1),
                     ("salt", "pinch", 1), ("chilli powder", "pinch", 1)],
     "steps": ["Grate the cucumber and squeeze out extra water.",
               "Whisk the curd smooth, then fold in cucumber and salt.",
               "Sprinkle roasted cumin and chilli powder on top."]},
    {"name": "Aloo Dahi Curry", "description": "Potatoes in a mild, tangy yogurt gravy.",
     "diet": "veg", "healthy": 0, "minutes": 30, "calories": 330,
     "ingredients": [("potato", "1 medium", 0), ("curd", "1/2 cup", 0), ("oil", "1 tbsp", 1),
                     ("cumin seeds", "1/2 tsp", 1), ("turmeric", "1/4 tsp", 1), ("chilli powder", "1/2 tsp", 1),
                     ("salt", "to taste", 1)],
     "steps": ["Boil and cube the potato.",
               "Heat oil, add cumin seeds. Lower the flame and add turmeric and chilli powder.",
               "Whisk curd with a splash of water and add to the pan. Stir gently so it doesn't split.",
               "Add potato and salt, simmer 8 minutes. Serve with rice."]},

    # ---------- SPINACH ----------
    {"name": "Palak Paneer", "description": "Paneer in a smooth spinach gravy.",
     "diet": "veg", "healthy": 1, "minutes": 30, "calories": 330,
     "ingredients": [("spinach", "1 cup, chopped", 0), ("paneer", "100 g", 0), ("onion", "1/2 small", 0),
                     ("tomato", "1/2 small", 0), ("oil", "1 tbsp", 1), ("cumin seeds", "1/4 tsp", 1),
                     ("garlic", "1 clove", 1), ("garam masala", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Blanch the spinach in hot water for 2 minutes. Drain and blend with a little water.",
               "Heat oil, add cumin seeds, garlic and onion. Cook until golden. Add tomato and cook until soft.",
               "Add the spinach puree, garam masala and salt. Simmer 5 minutes.",
               "Add paneer cubes and cook 3 more minutes."]},
    {"name": "Spinach Dal", "description": "Dal with spinach and onion. Simple and filling.",
     "diet": "veg", "healthy": 1, "minutes": 35, "calories": 280,
     "ingredients": [("dal", "1/3 cup (masoor or toor)", 0), ("spinach", "1 cup, chopped", 0), ("onion", "1 small", 0),
                     ("tomato", "1 small", 0), ("oil", "1 tsp", 1), ("cumin seeds", "1/4 tsp", 1),
                     ("turmeric", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Pressure-cook or boil the dal with turmeric and 1 cup water until soft.",
               "Heat oil, add cumin seeds and chopped onion. Cook until golden. Add tomato and cook 2 minutes.",
               "Add spinach and cook until wilted. Mix in the dal and salt. Simmer 5 minutes."]},
    {"name": "Spinach Egg Bhurji", "description": "Eggs scrambled with spinach and onion.",
     "diet": "non-veg", "healthy": 1, "minutes": 12, "calories": 240,
     "ingredients": [("egg", "2", 0), ("spinach", "1 cup, chopped", 0), ("onion", "2 tbsp, chopped", 0),
                     ("oil", "1 tsp", 1), ("turmeric", "pinch", 1), ("salt", "to taste", 1), ("pepper", "pinch", 1)],
     "steps": ["Sauté onion in oil for 2 minutes.",
               "Add spinach and turmeric. Cook until wilted.",
               "Pour in beaten eggs with salt and pepper. Stir until just set."]},

    # ---------- EGG ----------
    {"name": "Masala Omelette", "description": "Fluffy two-egg omelette with onion and green chilli.",
     "diet": "non-veg", "healthy": 1, "minutes": 10, "calories": 220,
     "ingredients": [("egg", "2", 0), ("onion", "2 tbsp, chopped", 0), ("green chilli", "1 small", 0),
                     ("butter", "1 tsp", 1), ("salt", "to taste", 1), ("pepper", "pinch", 1)],
     "steps": ["Beat the eggs with onion, chilli, salt and pepper.",
               "Melt butter in a non-stick pan on medium. Pour in the mixture.",
               "When the edges set, fold it in half and cook 1 more minute."]},
    {"name": "Egg Curry", "description": "Two boiled eggs in a spiced onion-tomato gravy.",
     "diet": "non-veg", "healthy": 1, "minutes": 30, "calories": 310,
     "ingredients": [("egg", "2", 0), ("onion", "1 medium", 0), ("tomato", "1 medium", 0),
                     ("oil", "1 tbsp", 1), ("chilli powder", "1/2 tsp", 1), ("turmeric", "1/4 tsp", 1),
                     ("garam masala", "1/4 tsp", 1), ("ginger garlic paste", "1/2 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Boil the eggs for 10 minutes, peel and make slits.",
               "Sauté chopped onion and ginger garlic paste in oil until golden. Add tomato and cook until mushy.",
               "Add turmeric, chilli powder, garam masala and salt with 1/2 cup water. Simmer 5 minutes.",
               "Add the eggs and simmer 5 more minutes."]},
    {"name": "Egg Sandwich", "description": "Spiced egg filling in toasted bread.",
     "diet": "non-veg", "healthy": 1, "minutes": 15, "calories": 300,
     "ingredients": [("egg", "2", 0), ("bread", "2 slices", 0), ("onion", "1 tbsp, chopped", 0),
                     ("butter", "1 tsp", 1), ("pepper", "pinch", 1), ("salt", "pinch", 1)],
     "steps": ["Boil eggs for 10 minutes, peel and mash. Mix with onion, salt and pepper.",
               "Spread the filling on one slice of bread, cover with the other.",
               "Butter the outside and toast on a pan until golden on both sides."]},

    # ---------- RICE ----------
    {"name": "Jeera Rice", "description": "Simple aromatic rice with cumin and ghee.",
     "diet": "veg", "healthy": 1, "minutes": 20, "calories": 280,
     "ingredients": [("rice", "1/2 cup raw", 0), ("cumin seeds", "1/2 tsp", 1), ("ghee", "1 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Wash the rice and soak 15 minutes.",
               "Heat ghee, add cumin seeds until they sizzle.",
               "Add drained rice, 1 cup water and salt. Cover and cook on low for 12 minutes. Fluff and serve."]},
    {"name": "Lemon Rice", "description": "Tangy South Indian rice with peanuts and curry leaves.",
     "diet": "veg", "healthy": 1, "minutes": 15, "calories": 290,
     "ingredients": [("rice", "1 cup cooked", 0), ("lemon", "1/2", 0), ("peanuts", "1 tbsp", 0),
                     ("mustard seeds", "1/2 tsp", 1), ("turmeric", "1/4 tsp", 1), ("oil", "1 tbsp", 1), ("salt", "to taste", 1)],
     "steps": ["Heat oil, add mustard seeds. When they splutter, add peanuts and roast 1 minute.",
               "Add turmeric and the cooked rice. Mix well.",
               "Squeeze in lemon juice and add salt. Toss and serve."]},
    {"name": "Veg Fried Rice", "description": "Indo-Chinese fried rice with carrot, peas and capsicum.",
     "diet": "veg", "healthy": 0, "minutes": 15, "calories": 370,
     "ingredients": [("rice", "1 cup cooked (cold is best)", 0), ("carrot", "1/4", 0), ("peas", "2 tbsp", 0),
                     ("capsicum", "1/4", 0), ("spring onion", "1", 0), ("oil", "1 tbsp", 1), ("soy sauce", "1 tbsp", 1),
                     ("garlic", "1 clove", 1), ("pepper", "pinch", 1)],
     "steps": ["Finely chop the carrot, capsicum and spring onion.",
               "Stir-fry garlic and vegetables in hot oil for 3 minutes.",
               "Add rice, soy sauce and pepper. Toss on high heat 3 minutes. Garnish with spring onion."]},
    {"name": "Tomato Rice", "description": "Rice cooked with a tangy onion-tomato masala.",
     "diet": "veg", "healthy": 1, "minutes": 25, "calories": 310,
     "ingredients": [("rice", "1 cup cooked", 0), ("tomato", "2 medium", 0), ("onion", "1 small", 0),
                     ("oil", "1 tbsp", 1), ("mustard seeds", "1/2 tsp", 1), ("turmeric", "1/4 tsp", 1),
                     ("chilli powder", "1/2 tsp", 1), ("garam masala", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Heat oil, add mustard seeds. When they splutter, add chopped onion and cook until golden.",
               "Add chopped tomato, turmeric, chilli powder, garam masala and salt. Cook until oil separates.",
               "Mix in the cooked rice and toss gently."]},

    # ---------- NOODLES ----------
    {"name": "Veg Hakka Noodles", "description": "Street-style stir-fried noodles with crunchy vegetables.",
     "diet": "veg", "healthy": 0, "minutes": 20, "calories": 400,
     "ingredients": [("noodles", "100 g", 0), ("carrot", "1/4", 0), ("capsicum", "1/4", 0), ("cabbage", "1/4 cup", 0),
                     ("spring onion", "1", 0), ("oil", "1 tbsp", 1), ("soy sauce", "1 tbsp", 1),
                     ("garlic", "1 clove", 1), ("pepper", "pinch", 1)],
     "steps": ["Boil noodles 3 minutes, drain and toss with a few drops of oil.",
               "Stir-fry garlic and chopped vegetables on high heat for 3 minutes.",
               "Add noodles, soy sauce and pepper. Toss 2 minutes and garnish with spring onion."]},
    {"name": "Egg Noodles", "description": "Quick stir-fried noodles with egg and capsicum.",
     "diet": "non-veg", "healthy": 0, "minutes": 15, "calories": 390,
     "ingredients": [("noodles", "100 g", 0), ("egg", "1", 0), ("capsicum", "1/4", 0), ("spring onion", "1", 0),
                     ("oil", "1 tbsp", 1), ("soy sauce", "1 tsp", 1), ("pepper", "pinch", 1)],
     "steps": ["Boil noodles 3 minutes and drain.",
               "Scramble the egg in oil and set aside. Stir-fry capsicum for 2 minutes.",
               "Add noodles, soy sauce and egg. Toss and garnish with spring onion."]},
    {"name": "Maggi Masala Upgrade", "description": "Instant noodles with onion, tomato and extra spice.",
     "diet": "veg", "healthy": 0, "minutes": 10, "calories": 350,
     "ingredients": [("noodles", "1 packet (70 g) instant", 0), ("onion", "1/4", 0), ("tomato", "1/4", 0),
                     ("green chilli", "1/2", 0), ("butter", "1 tsp", 1), ("garam masala", "pinch", 1)],
     "steps": ["Sauté chopped onion, tomato and chilli in butter for 2 minutes.",
               "Add 1 cup water and the Maggi tastemaker. Bring to a boil.",
               "Add noodles and cook until the water is absorbed. Sprinkle garam masala."]},

    # ---------- PASTA ----------
    {"name": "Aglio e Olio", "description": "Garlic, olive oil and chilli pasta. Ready in 15 minutes.",
     "diet": "veg", "healthy": 1, "minutes": 15, "calories": 380,
     "ingredients": [("pasta", "80 g", 0), ("garlic", "4 cloves", 1), ("oil", "2 tbsp", 1),
                     ("chilli flakes", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Boil pasta in salted water until al dente. Keep 1/4 cup of the water.",
               "Slice garlic and cook slowly in oil until light golden. Add chilli flakes.",
               "Toss the pasta in the garlic oil, adding a splash of pasta water to coat."]},
    {"name": "Pink Sauce Pasta", "description": "Mild tomato-cream style pasta. Kid friendly.",
     "diet": "veg", "healthy": 0, "minutes": 25, "calories": 430,
     "ingredients": [("pasta", "80 g", 0), ("tomato", "2 medium", 0), ("onion", "1/4", 0), ("milk", "1/2 cup", 0),
                     ("butter", "1 tsp", 1), ("garlic", "1 clove", 1), ("oregano", "pinch", 1), ("salt", "to taste", 1)],
     "steps": ["Boil pasta until soft and drain.",
               "Sauté chopped onion and garlic in butter. Add chopped tomato and cook until mushy.",
               "Stir in milk, oregano and salt, simmer 3 minutes. Toss with the pasta."]},
    {"name": "Veggie Tomato Pasta", "description": "Pasta with carrot, capsicum and tomato sauce.",
     "diet": "veg", "healthy": 1, "minutes": 25, "calories": 360,
     "ingredients": [("pasta", "80 g", 0), ("tomato", "2 medium", 0), ("carrot", "1/4", 0), ("capsicum", "1/4", 0),
                     ("oil", "1 tbsp", 1), ("garlic", "1 clove", 1), ("oregano", "pinch", 1), ("salt", "to taste", 1)],
     "steps": ["Boil the pasta until soft and drain.",
               "Sauté garlic, diced carrot and capsicum in oil for 4 minutes.",
               "Add chopped tomato, oregano and salt. Cook 8 minutes, then toss with the pasta."]},

    # ---------- DAL / CHICKPEAS / CHICKEN / OTHERS ----------
    {"name": "Simple Dal Tadka", "description": "Yellow dal finished with a sizzling onion-cumin tadka.",
     "diet": "veg", "healthy": 1, "minutes": 35, "calories": 260,
     "ingredients": [("dal", "1/3 cup (toor or moong)", 0), ("tomato", "1 small", 0), ("onion", "1/4", 0),
                     ("oil", "1 tbsp", 1), ("cumin seeds", "1/2 tsp", 1), ("turmeric", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Pressure-cook or boil the dal with turmeric, tomato and 1 cup water until soft. Mash it lightly.",
               "Heat oil, add cumin seeds. When they sizzle, add chopped onion and cook until golden.",
               "Pour the tadka into the dal, add salt and simmer 3 minutes."]},
    {"name": "Dal Khichdi", "description": "Comforting one-pot rice and lentils with carrot and peas.",
     "diet": "veg", "healthy": 1, "minutes": 30, "calories": 330,
     "ingredients": [("rice", "1/3 cup raw", 0), ("dal", "1/4 cup (moong)", 0), ("carrot", "1/4", 0), ("peas", "2 tbsp", 0),
                     ("ghee", "1 tsp", 1), ("cumin seeds", "1/2 tsp", 1), ("turmeric", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Wash the rice and dal together.",
               "Heat ghee, add cumin seeds, then the carrot and peas for 2 minutes.",
               "Add rice, dal, turmeric, salt and 2 1/2 cups water. Cook on low, stirring often, for 20 minutes until soft."]},
    {"name": "Chana Masala", "description": "Chickpeas in a spiced onion-tomato gravy.",
     "diet": "veg", "healthy": 1, "minutes": 25, "calories": 380,
     "ingredients": [("chickpeas", "1 small can (about 200 g), drained", 0), ("onion", "1 small", 0),
                     ("tomato", "1 medium", 0), ("oil", "1 tbsp", 1), ("cumin seeds", "1/2 tsp", 1),
                     ("chilli powder", "1/2 tsp", 1), ("garam masala", "1/2 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Heat oil, add cumin seeds and chopped onion. Cook until golden.",
               "Add tomato and spices. Cook until mushy.",
               "Add chickpeas and 1/2 cup water. Simmer 10 minutes and serve with roti or rice."]},
    {"name": "Garlic Chicken Stir-fry", "description": "Chicken and capsicum in a quick garlic-soy sauce.",
     "diet": "non-veg", "healthy": 1, "minutes": 25, "calories": 330,
     "ingredients": [("chicken", "120 g boneless", 0), ("capsicum", "1/2", 0), ("onion", "1/4", 0),
                     ("soy sauce", "1 tbsp", 1), ("garlic", "2 cloves", 1), ("oil", "1 tbsp", 1), ("pepper", "pinch", 1), ("salt", "to taste", 1)],
     "steps": ["Cut chicken into small pieces and season with salt and pepper.",
               "Cook chicken in hot oil for 6 to 7 minutes until cooked through. Set aside.",
               "Stir-fry garlic, onion and capsicum for 2 minutes. Add chicken back with soy sauce and toss."]},
    {"name": "Chicken Curry", "description": "Simple home-style chicken curry for one.",
     "diet": "non-veg", "healthy": 0, "minutes": 40, "calories": 420,
     "ingredients": [("chicken", "150 g with bone or boneless", 0), ("onion", "1 medium", 0), ("tomato", "1 medium", 0),
                     ("oil", "1 tbsp", 1), ("ginger garlic paste", "1 tsp", 1), ("chilli powder", "1/2 tsp", 1),
                     ("turmeric", "1/4 tsp", 1), ("garam masala", "1/2 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Sauté chopped onion in oil until golden. Add ginger garlic paste and cook 1 minute.",
               "Add tomato and spices, cook until mushy.",
               "Add chicken and 1/2 cup water. Cover and cook on medium for 20 to 25 minutes until tender."]},
    {"name": "Cabbage Carrot Sabzi", "description": "Quick dry sabzi with cabbage, carrot and peas.",
     "diet": "veg", "healthy": 1, "minutes": 15, "calories": 130,
     "ingredients": [("cabbage", "1/2 cup, shredded", 0), ("carrot", "1/4", 0), ("peas", "2 tbsp", 0),
                     ("oil", "1 tsp", 1), ("mustard seeds", "1/2 tsp", 1), ("turmeric", "pinch", 1), ("salt", "to taste", 1)],
     "steps": ["Heat oil, add mustard seeds and let them splutter.",
               "Add shredded cabbage, grated carrot and peas. Sprinkle turmeric and salt.",
               "Cover and cook 8 minutes on low, stirring now and then."]},
    {"name": "Masala Oats", "description": "Savoury oats with onion, carrot and peas for breakfast or dinner.",
     "diet": "veg", "healthy": 1, "minutes": 12, "calories": 260,
     "ingredients": [("oats", "1/2 cup", 0), ("onion", "2 tbsp, chopped", 0), ("carrot", "2 tbsp, grated", 0),
                     ("peas", "2 tbsp", 0), ("oil", "1 tsp", 1), ("mustard seeds", "1/4 tsp", 1), ("salt", "to taste", 1)],
     "steps": ["Heat oil, add mustard seeds. Add onion, carrot and peas, cook 3 minutes.",
               "Add oats and 1 cup water. Stir and simmer 3 minutes until thick.",
               "Add salt and serve hot."]},
    {"name": "Peas Pulao", "description": "Light pulao with green peas and whole spices.",
     "diet": "veg", "healthy": 1, "minutes": 30, "calories": 340,
     "ingredients": [("rice", "1/2 cup raw", 0), ("peas", "1/4 cup", 0), ("onion", "1/4", 0),
                     ("ghee", "1 tsp", 1), ("cumin seeds", "1/2 tsp", 1), ("garam masala", "pinch", 1), ("salt", "to taste", 1)],
     "steps": ["Wash and soak the rice for 15 minutes.",
               "Heat ghee, add cumin seeds, then chopped onion. Cook until golden. Add peas and garam masala.",
               "Add drained rice, 1 cup water and salt. Cover and cook on low for 15 minutes."]},
]


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def normalize(text):
    text = " ".join((text or "").lower().strip().split())
    return ALIASES.get(text, text)


def seed(conn):
    for r in RECIPES:
        cur = conn.execute(
            "INSERT OR IGNORE INTO recipes (name, description, diet, healthy, minutes, calories) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (r["name"], r["description"], r["diet"], r["healthy"], r["minutes"], r["calories"]),
        )
        if cur.rowcount == 0:
            continue  # already in the database
        rid = cur.lastrowid
        conn.executemany(
            "INSERT INTO recipe_ingredients (recipe_id, ingredient, amount, is_staple) VALUES (?, ?, ?, ?)",
            [(rid, name, amount, staple) for name, amount, staple in r["ingredients"]],
        )
        conn.executemany(
            "INSERT INTO steps (recipe_id, step_no, text) VALUES (?, ?, ?)",
            [(rid, i + 1, text) for i, text in enumerate(r["steps"])],
        )
    conn.commit()


def init_recipe_db():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    seed(conn)
    conn.close()


def _filters(diet=None, healthy=None):
    clauses, params = [], []
    if diet:
        clauses.append("r.diet = ?")
        params.append(diet)
    if healthy is not None:
        clauses.append("r.healthy = ?")
        params.append(int(healthy))
    where = (" AND " + " AND ".join(clauses)) if clauses else ""
    return where, params


def _full_recipe(conn, row):
    ings = conn.execute(
        "SELECT ingredient, amount FROM recipe_ingredients WHERE recipe_id = ?",
        (row["id"],),
    ).fetchall()
    steps = conn.execute(
        "SELECT text FROM steps WHERE recipe_id = ? ORDER BY step_no",
        (row["id"],),
    ).fetchall()
    return {
        "name": row["name"],
        "description": row["description"],
        "diet": row["diet"],
        "healthy": bool(row["healthy"]),
        "total_time": f"{row['minutes']} min",
        "calories": row["calories"],
        "servings": 1,
        "ingredients": [f"{i['ingredient'].title()} - {i['amount']}" for i in ings],
        "steps": [{"step": n + 1, "text": s["text"]} for n, s in enumerate(steps)],
    }


def find_by_ingredient(item, diet=None, healthy=None):
    """Recipes that need this ingredient (staples don't count)."""
    item = normalize(item)
    where, params = _filters(diet, healthy)
    conn = _connect()
    rows = conn.execute(
        f"""SELECT DISTINCT r.* FROM recipes r
            JOIN recipe_ingredients ri ON ri.recipe_id = r.id
            WHERE ri.ingredient = ? AND ri.is_staple = 0 {where}
            ORDER BY r.minutes LIMIT 12""",
        [item, *params],
    ).fetchall()
    result = [_full_recipe(conn, r) for r in rows]
    conn.close()
    return result


def cook_with_what_i_have(items, diet=None, healthy=None):
    """Recipes you can make using ONLY the given items plus staples."""
    have = {normalize(i) for i in items if i.strip()}
    where, params = _filters(diet, healthy)
    conn = _connect()
    rows = conn.execute(f"SELECT r.* FROM recipes r WHERE 1=1 {where}", params).fetchall()
    result = []
    for row in rows:
        needed = {
            r["ingredient"] for r in conn.execute(
                "SELECT ingredient FROM recipe_ingredients WHERE recipe_id = ? AND is_staple = 0",
                (row["id"],),
            )
        }
        if needed and needed <= have:
            result.append(_full_recipe(conn, row))
    conn.close()
    return result