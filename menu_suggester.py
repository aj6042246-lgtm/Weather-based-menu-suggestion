"""
menu_suggester.py - Suggests weather-appropriate food and beverages
"""

MENU_DATABASE = {
    "Hot": {
        "theme": "🌞 Cooling & Refreshing Menu",
        "description": "Light, cold, and hydrating foods to beat the heat",
        "breakfast": [
            {"item": "Fresh Fruit Bowl", "desc": "Seasonal fruits with mint & honey drizzle", "cal": "180 kcal"},
            {"item": "Cold Smoothie Bowl", "desc": "Mango, banana, coconut milk, chia seeds", "cal": "290 kcal"},
            {"item": "Yogurt Parfait", "desc": "Greek yogurt, granola, berries, honey", "cal": "240 kcal"},
            {"item": "Cucumber Mint Cooler", "desc": "Fresh cucumber juice with mint and lemon", "cal": "45 kcal"},
        ],
        "lunch": [
            {"item": "Cold Pasta Salad", "desc": "Penne, veggies, olive oil, herbs dressing", "cal": "380 kcal"},
            {"item": "Chilled Gazpacho Soup", "desc": "Cold tomato soup with veggies — Spanish style", "cal": "120 kcal"},
            {"item": "Grilled Chicken Salad", "desc": "Light greens, grilled chicken, citrus vinaigrette", "cal": "320 kcal"},
            {"item": "Watermelon Feta Salad", "desc": "Watermelon cubes, feta, mint, balsamic", "cal": "200 kcal"},
        ],
        "dinner": [
            {"item": "Chilled Seafood Platter", "desc": "Prawns, crab, fish — cold with dipping sauces", "cal": "450 kcal"},
            {"item": "Cold Noodle Bowl", "desc": "Sesame noodles, cucumber, peanut sauce", "cal": "390 kcal"},
            {"item": "Grilled Paneer Salad", "desc": "Light grilled paneer with fresh veggies", "cal": "310 kcal"},
        ],
        "beverages": [
            "🍋 Lemonade / Nimbu Pani", "🥭 Mango Lassi", "🌿 Mint Mojito (Mocktail)",
            "🍉 Watermelon Juice", "🥥 Tender Coconut Water", "❄️ Iced Green Tea"
        ],
        "desserts": [
            "🍨 Kulfi / Ice Cream", "🧊 Shaved Ice / Gola", "🍧 Mango Sorbet", "🍮 Cold Rasgulla"
        ]
    },

    "Warm": {
        "theme": "☀️ Fresh & Light Menu",
        "description": "Balanced, fresh meals great for warm pleasant weather",
        "breakfast": [
            {"item": "Poha / Upma", "desc": "Light flattened rice with veggies and spices", "cal": "200 kcal"},
            {"item": "Vegetable Omelette", "desc": "3-egg omelette with bell peppers, onions", "cal": "260 kcal"},
            {"item": "Avocado Toast", "desc": "Multigrain bread, avocado, cherry tomatoes", "cal": "310 kcal"},
            {"item": "Fresh Orange Juice", "desc": "Freshly squeezed seasonal oranges", "cal": "90 kcal"},
        ],
        "lunch": [
            {"item": "Dal Khichdi", "desc": "Comfort rice-lentil dish with ghee tadka", "cal": "380 kcal"},
            {"item": "Club Sandwich", "desc": "Triple-decker with grilled chicken, lettuce, tomato", "cal": "440 kcal"},
            {"item": "Vegetable Biryani", "desc": "Fragrant basmati rice with mixed veggies", "cal": "520 kcal"},
            {"item": "Thai Green Curry", "desc": "Coconut milk curry with veggies/chicken, jasmine rice", "cal": "480 kcal"},
        ],
        "dinner": [
            {"item": "Grilled Fish Tikka", "desc": "Marinated fish on skewer with mint chutney", "cal": "350 kcal"},
            {"item": "Butter Naan & Paneer Makhani", "desc": "Creamy tomato-based paneer curry", "cal": "580 kcal"},
            {"item": "Pasta Primavera", "desc": "Spring vegetables with light cream sauce", "cal": "420 kcal"},
        ],
        "beverages": [
            "☕ Masala Chai", "🧃 Fresh Lime Soda", "🥤 Buttermilk / Chaas",
            "🍵 Iced Tea", "🌸 Rose Sharbat", "💧 Infused Water (Lemon & Cucumber)"
        ],
        "desserts": [
            "🍮 Gulab Jamun", "🍦 Soft Serve Ice Cream", "🧁 Mango Cheesecake", "🍬 Rasgulla"
        ]
    },

    "Mild": {
        "theme": "🌤️ All-Day Comfort Menu",
        "description": "Wholesome and satisfying meals for pleasant mild weather",
        "breakfast": [
            {"item": "Masala Dosa", "desc": "Crispy rice crepe with potato filling & chutneys", "cal": "340 kcal"},
            {"item": "Pancakes with Maple Syrup", "desc": "Fluffy pancakes, butter, fresh fruits", "cal": "420 kcal"},
            {"item": "Idli Sambar", "desc": "Soft steamed rice cakes with lentil soup", "cal": "250 kcal"},
            {"item": "Fruit Juice + Toast", "desc": "Mixed fruit juice with buttered multigrain toast", "cal": "280 kcal"},
        ],
        "lunch": [
            {"item": "Chole Bhature", "desc": "Spicy chickpea curry with deep-fried bread", "cal": "620 kcal"},
            {"item": "Caesar Salad + Soup", "desc": "Classic Caesar salad with tomato basil soup", "cal": "360 kcal"},
            {"item": "Chicken Burger", "desc": "Crispy chicken patty, lettuce, cheese, fries", "cal": "580 kcal"},
        ],
        "dinner": [
            {"item": "Rogan Josh + Rice", "desc": "Aromatic Kashmiri lamb curry with steamed rice", "cal": "540 kcal"},
            {"item": "Pizza (Wood-fired)", "desc": "Thin crust pizza with fresh toppings of choice", "cal": "650 kcal"},
            {"item": "Grilled Veg Platter", "desc": "Seasonal grilled vegetables with hummus & pita", "cal": "380 kcal"},
        ],
        "beverages": [
            "☕ Filter Coffee", "🍵 Green Tea", "🧃 Sugarcane Juice",
            "🥛 Cold Coffee", "🍋 Lemonade", "🌿 Herbal Tea"
        ],
        "desserts": [
            "🍮 Kheer / Rice Pudding", "🎂 Chocolate Brownie", "🍨 Kulfi", "🧁 Pastry of the Day"
        ]
    },

    "Cool": {
        "theme": "🍂 Warm Comfort Menu",
        "description": "Warming and hearty foods for cool, crisp weather",
        "breakfast": [
            {"item": "Hot Porridge / Oatmeal", "desc": "Creamy oats with nuts, honey, warm milk", "cal": "310 kcal"},
            {"item": "Stuffed Paratha + Pickle", "desc": "Whole wheat paratha stuffed with aloo/paneer", "cal": "420 kcal"},
            {"item": "French Toast", "desc": "Egg-dipped bread, caramelized, with jam/butter", "cal": "380 kcal"},
            {"item": "Hot Chocolate", "desc": "Rich Belgian hot chocolate with cream topping", "cal": "220 kcal"},
        ],
        "lunch": [
            {"item": "Dal Makhani + Roti", "desc": "Slow-cooked black lentils, butter, cream", "cal": "560 kcal"},
            {"item": "Corn Soup + Sandwich", "desc": "Hot sweet corn soup with grilled sandwich", "cal": "410 kcal"},
            {"item": "Butter Chicken + Naan", "desc": "Tomato-based chicken curry with buttery naan", "cal": "620 kcal"},
        ],
        "dinner": [
            {"item": "Lamb Stew", "desc": "Slow-cooked vegetables and lamb in rich gravy", "cal": "580 kcal"},
            {"item": "Pumpkin Soup + Bread", "desc": "Creamy roasted pumpkin soup, crusty bread", "cal": "320 kcal"},
            {"item": "Vegetable Risotto", "desc": "Creamy Italian rice with seasonal vegetables", "cal": "490 kcal"},
        ],
        "beverages": [
            "☕ Cappuccino / Latte", "🍵 Masala Chai", "🍫 Hot Chocolate",
            "🌿 Ginger Lemon Tea", "🧄 Turmeric Milk / Golden Milk", "🍎 Hot Apple Cider"
        ],
        "desserts": [
            "🍮 Warm Gajar Halwa", "🍰 Apple Crumble", "🍮 Bread Pudding", "🍫 Chocolate Lava Cake"
        ]
    },

    "Cold": {
        "theme": "🥶 Hot & Hearty Winter Menu",
        "description": "Rich, warming comfort food to fight the cold",
        "breakfast": [
            {"item": "Hot Pongal", "desc": "Savory rice-lentil dish with pepper and ghee", "cal": "380 kcal"},
            {"item": "Eggs Benedict", "desc": "Poached eggs, ham, hollandaise on English muffin", "cal": "490 kcal"},
            {"item": "Saoji Mutton Rassa", "desc": "Spicy mutton soup — winter special", "cal": "350 kcal"},
            {"item": "Adrak Wali Chai + Rusk", "desc": "Ginger tea with crispy double-baked biscuit", "cal": "130 kcal"},
        ],
        "lunch": [
            {"item": "Sarson Da Saag + Makki Roti", "desc": "Mustard greens curry with corn flatbread", "cal": "480 kcal"},
            {"item": "Bone Broth Soup", "desc": "Slow-cooked rich bone broth with veggies", "cal": "290 kcal"},
            {"item": "Chicken Hot Pot", "desc": "Steaming pot of chicken, noodles, veggies", "cal": "540 kcal"},
        ],
        "dinner": [
            {"item": "Mutton Biryani", "desc": "Rich slow-cooked rice with tender mutton", "cal": "680 kcal"},
            {"item": "Baked Whole Fish", "desc": "Herb-crusted fish with roasted winter veggies", "cal": "520 kcal"},
            {"item": "Paneer Tikka Masala", "desc": "Smoky paneer in rich tomato-cashew gravy", "cal": "580 kcal"},
        ],
        "beverages": [
            "🍵 Kahwa (Kashmiri Tea)", "☕ Strong Espresso", "🧄 Garlic Ginger Tea",
            "🌿 Tulsi Ginger Lemon Tea", "🍫 Hot Chocolate", "🥛 Warm Haldi Doodh"
        ],
        "desserts": [
            "🍮 Hot Halwa", "🍪 Gingerbread Cookies", "🥧 Warm Apple Pie", "🍫 Chocolate Fondue"
        ]
    },

    "Rainy": {
        "theme": "🌧️ Monsoon Comfort Menu",
        "description": "Hot, crispy, and soul-warming food perfect for a rainy day",
        "breakfast": [
            {"item": "Vada Pav", "desc": "Mumbai's iconic spiced potato bun — monsoon must!", "cal": "310 kcal"},
            {"item": "Pakoda Platter", "desc": "Crispy onion, spinach, paneer fritters", "cal": "350 kcal"},
            {"item": "Maggi / Instant Noodles", "desc": "Hot masala noodles — rainy day classic", "cal": "280 kcal"},
            {"item": "Ginger Tea", "desc": "Strong adrak chai — essential for rain days", "cal": "80 kcal"},
        ],
        "lunch": [
            {"item": "Khichdi + Papad + Pickle", "desc": "Comforting lentil rice with crunchy papad", "cal": "420 kcal"},
            {"item": "Hot Mushroom Soup", "desc": "Creamy wild mushroom soup with bread croutons", "cal": "250 kcal"},
            {"item": "Bhajiya / Bhelpuri", "desc": "Mumbai street snacks perfect for monsoon", "cal": "280 kcal"},
        ],
        "dinner": [
            {"item": "Samosa + Hot Chai", "desc": "Crispy potato samosa with masala chai", "cal": "320 kcal"},
            {"item": "Pav Bhaji", "desc": "Spiced vegetable mash with buttered bread rolls", "cal": "480 kcal"},
            {"item": "Chicken Soup + Garlic Bread", "desc": "Rich chicken broth with toasted garlic bread", "cal": "380 kcal"},
        ],
        "beverages": [
            "☕ Masala Chai (Ginger, Cardamom)", "🍵 Tulsi Tea", "🌿 Adrak Lemon Honey Tea",
            "☕ Filter Coffee", "🍵 Green Tea", "🧃 Hot Kokum Sherbet"
        ],
        "desserts": [
            "🍮 Hot Jalebi", "🍮 Moong Dal Halwa", "🍩 Hot Gulab Jamun", "🍮 Kheer"
        ]
    },

    "Snowy": {
        "theme": "❄️ Alpine Warmth Menu",
        "description": "Rich, calorie-dense foods to keep you warm in snowfall",
        "breakfast": [
            {"item": "Belgian Waffles", "desc": "Thick waffles with whipped cream and maple syrup", "cal": "520 kcal"},
            {"item": "Eggs & Bacon", "desc": "Classic full English breakfast with toast", "cal": "580 kcal"},
            {"item": "Hot Porridge with Dates & Nuts", "desc": "Energy-packed oatmeal for cold days", "cal": "390 kcal"},
        ],
        "lunch": [
            {"item": "Cheese Fondue", "desc": "Melted Swiss cheese with bread cubes — Alpine classic", "cal": "650 kcal"},
            {"item": "French Onion Soup", "desc": "Caramelized onions in beef broth, cheesy crust", "cal": "320 kcal"},
            {"item": "Hearty Beef Stew", "desc": "Slow-cooked beef chunks with root vegetables", "cal": "580 kcal"},
        ],
        "dinner": [
            {"item": "Lamb Chops", "desc": "Herb-marinated grilled lamb with mashed potato", "cal": "640 kcal"},
            {"item": "Hot Pot Shabu Shabu", "desc": "Japanese-style communal hot pot with meats/veggies", "cal": "510 kcal"},
        ],
        "beverages": [
            "☕ Mulled Wine (Hot)", "🍫 Swiss Hot Chocolate", "🌿 Cinnamon Tea",
            "🥛 Warm Eggnog", "☕ Strong Black Coffee", "🫖 Spiced Apple Tea"
        ],
        "desserts": [
            "🍫 Chocolate Brownie (warm)", "🥧 Apple Strudel", "🍮 Crème Brûlée", "🍪 Gingerbread"
        ]
    },

    "Stormy": {
        "theme": "⛈️ Storm Comfort Menu",
        "description": "Stay indoors and enjoy warming, comforting food during storms",
        "breakfast": [
            {"item": "Masala Omelette + Toast", "desc": "Spiced egg omelette with buttered toast", "cal": "320 kcal"},
            {"item": "Hot Upma", "desc": "Semolina with vegetables — light and warm", "cal": "260 kcal"},
        ],
        "lunch": [
            {"item": "Rajma Chawal", "desc": "Kidney bean curry with steamed basmati rice", "cal": "520 kcal"},
            {"item": "Tomato Basil Soup + Sandwich", "desc": "Classic combo for stormy days", "cal": "380 kcal"},
        ],
        "dinner": [
            {"item": "Dum Biryani (Veg/Non-veg)", "desc": "Slow-cooked sealed biryani with raita", "cal": "650 kcal"},
            {"item": "Hot Dal Tadka + Jeera Rice", "desc": "Tempered lentils with cumin-scented rice", "cal": "480 kcal"},
        ],
        "beverages": [
            "☕ Ginger Tea", "🍫 Hot Chocolate", "☕ Coffee",
            "🌿 Tulsi Tea", "🥛 Warm Milk", "🧄 Kadha (Herbal Drink)"
        ],
        "desserts": [
            "🍮 Halwa", "🍩 Gulab Jamun", "🍮 Payasam", "🍫 Hot Brownie"
        ]
    },

    "Humid": {
        "theme": "💧 Light Tropical Menu",
        "description": "Light, fresh, and easy-to-digest food for humid conditions",
        "breakfast": [
            {"item": "Idli + Coconut Chutney", "desc": "Light steamed cakes with fresh coconut chutney", "cal": "220 kcal"},
            {"item": "Fruit Salad", "desc": "Chilled tropical fruits — papaya, pineapple, banana", "cal": "160 kcal"},
        ],
        "lunch": [
            {"item": "Rice + Curry Leaves Fish Curry", "desc": "Light coastal fish curry with steamed rice", "cal": "460 kcal"},
            {"item": "Curd Rice", "desc": "Tempered yogurt rice — cooling and light", "cal": "290 kcal"},
        ],
        "dinner": [
            {"item": "Grilled Prawns", "desc": "Light grilled prawns with lemon and herbs", "cal": "320 kcal"},
            {"item": "Vegetable Clear Soup + Bread", "desc": "Light broth-based soup with crusty bread", "cal": "240 kcal"},
        ],
        "beverages": [
            "🥥 Coconut Water", "🍋 Nimbu Pani", "🥭 Aam Panna (Mango Cooler)",
            "🌿 Mint Lemonade", "🍵 Cold Green Tea", "🧃 Sugarcane Juice"
        ],
        "desserts": [
            "🥭 Mango Sorbet", "🍨 Coconut Ice Cream", "🍧 Fruit Popsicle", "🍮 Chilled Rasmalai"
        ]
    }
}


def suggest_menu(weather_data: dict) -> dict:
    """
    Return a weather-appropriate menu.

    Args:
        weather_data (dict): Processed weather information

    Returns:
        dict: Menu with breakfast, lunch, dinner, beverages, desserts
    """
    weather_type = weather_data.get("weather_type", "Mild")
    return MENU_DATABASE.get(weather_type, MENU_DATABASE["Mild"])
