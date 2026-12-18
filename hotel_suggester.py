"""
hotel_suggester.py - Suggests hotel types and features based on weather conditions
"""

# Hotel data: Each hotel type has features best suited for weather conditions
HOTEL_DATABASE = {
    "Hot": [
        {
            "name": "Azure Pool Resort",
            "type": "Luxury Beach Resort",
            "rating": "⭐⭐⭐⭐⭐",
            "price_range": "₹8,000 - ₹15,000/night",
            "features": ["Outdoor infinity pool", "Air-conditioned rooms", "Shaded gardens",
                         "Ice cold drinks bar", "Spa & wellness center"],
            "why_recommended": "Perfect for hot weather with multiple pools and cool retreats",
            "amenities": "🏊 Pool | ❄️ AC | 🍹 Bar | 💆 Spa | 🌿 Garden"
        },
        {
            "name": "Hilltop Breeze Hotel",
            "type": "Hill Station Retreat",
            "rating": "⭐⭐⭐⭐",
            "price_range": "₹4,500 - ₹9,000/night",
            "features": ["Natural ventilation", "Mountain views", "Cool temperature",
                         "Outdoor seating", "Local cuisine"],
            "why_recommended": "Elevated location provides natural coolness away from city heat",
            "amenities": "🏔️ Views | 🌬️ Cool Air | 🍽️ Dining | 🌄 Sunrise"
        },
        {
            "name": "Desert Oasis Inn",
            "type": "Boutique Hotel",
            "rating": "⭐⭐⭐⭐",
            "price_range": "₹3,500 - ₹7,000/night",
            "features": ["Underground cooling", "Courtyard fountains", "Traditional architecture",
                         "Rooftop dining at night", "Light cotton bedding"],
            "why_recommended": "Designed for desert heat with traditional cooling techniques",
            "amenities": "⛲ Fountain | 🌙 Rooftop | 🎨 Heritage | 🥗 Healthy Menu"
        },
    ],

    "Warm": [
        {
            "name": "Sunset Garden Hotel",
            "type": "Garden Resort",
            "rating": "⭐⭐⭐⭐⭐",
            "price_range": "₹5,000 - ₹10,000/night",
            "features": ["Outdoor dining", "Garden walks", "Terrace rooms",
                         "Swimming pool", "Cycling trails"],
            "why_recommended": "Great weather for outdoor activities and garden ambiance",
            "amenities": "🌸 Garden | 🚴 Cycling | 🏊 Pool | 🌅 Terrace"
        },
        {
            "name": "Heritage Grand Palace",
            "type": "Heritage Hotel",
            "rating": "⭐⭐⭐⭐⭐",
            "price_range": "₹7,000 - ₹20,000/night",
            "features": ["Historic architecture", "Courtyard events", "Cultural performances",
                         "Outdoor banquet", "Premium suites"],
            "why_recommended": "Warm weather ideal for palace courtyard dining and events",
            "amenities": "🏛️ Heritage | 🎭 Culture | 🍽️ Fine Dining | 👑 Luxury"
        },
        {
            "name": "Travellers Inn",
            "type": "Budget Friendly Hotel",
            "rating": "⭐⭐⭐",
            "price_range": "₹1,200 - ₹2,500/night",
            "features": ["Central location", "Clean rooms", "Rooftop hangout",
                         "Budget meals", "City sightseeing access"],
            "why_recommended": "Perfect warm weather for sightseeing on a budget",
            "amenities": "📍 Central | 🏙️ City View | 💰 Budget | 🗺️ Tourist Info"
        },
    ],

    "Mild": [
        {
            "name": "Countryside Manor",
            "type": "Country House Hotel",
            "rating": "⭐⭐⭐⭐",
            "price_range": "₹4,000 - ₹8,000/night",
            "features": ["Nature trails", "Fresh air rooms", "Bonfire evenings",
                         "Farm-to-table meals", "Bird watching"],
            "why_recommended": "Mild weather is perfect for nature and countryside exploration",
            "amenities": "🌾 Nature | 🔥 Bonfire | 🐦 Wildlife | 🥗 Farm Fresh"
        },
        {
            "name": "City Centre Stay",
            "type": "Business Hotel",
            "rating": "⭐⭐⭐⭐",
            "price_range": "₹3,000 - ₹6,000/night",
            "features": ["Conference rooms", "Rooftop restaurant", "Walking distance to market",
                         "High-speed WiFi", "Gym & fitness center"],
            "why_recommended": "Pleasant weather for business and leisure city walks",
            "amenities": "💼 Business | 📶 WiFi | 🏋️ Gym | 🍽️ Restaurant"
        },
    ],

    "Cool": [
        {
            "name": "The Cozy Cabin Lodge",
            "type": "Mountain Lodge",
            "rating": "⭐⭐⭐⭐",
            "price_range": "₹3,500 - ₹7,500/night",
            "features": ["Fireplace in rooms", "Hot tub", "Forest trekking",
                         "Hot beverages lounge", "Wool blankets & cozy beds"],
            "why_recommended": "Cool weather is perfect for lodge-style cozy mountain retreat",
            "amenities": "🔥 Fireplace | ♨️ Hot Tub | 🥾 Trekking | ☕ Lounge"
        },
        {
            "name": "Vineyard Estate Hotel",
            "type": "Wine Country Hotel",
            "rating": "⭐⭐⭐⭐⭐",
            "price_range": "₹6,000 - ₹14,000/night",
            "features": ["Wine tasting tours", "Indoor dining hall", "Heated pool",
                         "Evening bonfires", "Gourmet restaurant"],
            "why_recommended": "Cool evenings perfect for wine tasting and gourmet dining",
            "amenities": "🍷 Wine | 🍽️ Gourmet | 🔥 Bonfire | 🌿 Estate"
        },
    ],

    "Cold": [
        {
            "name": "Snow Peak Chalet",
            "type": "Winter Ski Resort",
            "rating": "⭐⭐⭐⭐⭐",
            "price_range": "₹7,000 - ₹18,000/night",
            "features": ["Ski-in ski-out access", "Heated indoor pool", "Après-ski bar",
                         "Wood-burning fireplaces", "Hot springs"],
            "why_recommended": "Fully equipped for cold weather with winter sports facilities",
            "amenities": "⛷️ Skiing | ♨️ Hot Spring | 🔥 Fireplace | 🍺 Bar"
        },
        {
            "name": "Warm Hearth Guesthouse",
            "type": "Heritage Guesthouse",
            "rating": "⭐⭐⭐",
            "price_range": "₹1,500 - ₹3,000/night",
            "features": ["Central heating", "Homestyle cooking", "Reading room",
                         "Hot water 24/7", "Blanket service"],
            "why_recommended": "Budget-friendly warm shelter for cold weather travelers",
            "amenities": "🏠 Homely | 🍲 Home Food | 📚 Reading | 🛏️ Comfortable"
        },
    ],

    "Rainy": [
        {
            "name": "Rainforest Retreat",
            "type": "Eco Resort",
            "rating": "⭐⭐⭐⭐",
            "price_range": "₹4,000 - ₹9,000/night",
            "features": ["Covered walkways", "Rain view balconies", "Indoor spa",
                         "Waterfall views", "Herbal wellness programs"],
            "why_recommended": "Designed for rainy weather — rain is the experience here",
            "amenities": "🌧️ Rain Views | 🌿 Eco | 💆 Spa | 🌊 Waterfall"
        },
        {
            "name": "The Grand Shelter Hotel",
            "type": "Luxury City Hotel",
            "rating": "⭐⭐⭐⭐⭐",
            "price_range": "₹6,000 - ₹12,000/night",
            "features": ["Indoor pool", "Multiple restaurants", "Movie lounge",
                         "Shopping arcade inside", "Fully covered parking"],
            "why_recommended": "Everything indoors — perfect to stay comfortable during rain",
            "amenities": "🏊 Indoor Pool | 🎬 Lounge | 🛍️ Shopping | 🍽️ Multi-cuisine"
        },
    ],

    "Snowy": [
        {
            "name": "White Winter Resort",
            "type": "Snow Resort",
            "rating": "⭐⭐⭐⭐⭐",
            "price_range": "₹9,000 - ₹20,000/night",
            "features": ["Snow activities", "Igloos & snow rooms", "Heated lounges",
                         "Hot chocolate bar", "Photography tours"],
            "why_recommended": "A magical snowy experience with premium winter amenities",
            "amenities": "❄️ Snow Fun | 📸 Photography | 🍫 Hot Choco | 🏔️ Alpine"
        },
    ],

    "Stormy": [
        {
            "name": "The Fortress Hotel",
            "type": "Safe Luxury Hotel",
            "rating": "⭐⭐⭐⭐⭐",
            "price_range": "₹5,000 - ₹11,000/night",
            "features": ["Storm-proof structure", "Emergency power backup",
                         "Indoor entertainment zone", "24/7 room service", "Storm viewing lounge"],
            "why_recommended": "Safe and comfortable refuge during storms with premium comforts",
            "amenities": "🏰 Safe | ⚡ Backup Power | 🎮 Entertainment | 🍽️ Room Service"
        },
    ],

    "Humid": [
        {
            "name": "Breezy Bay Hotel",
            "type": "Coastal Hotel",
            "rating": "⭐⭐⭐⭐",
            "price_range": "₹4,500 - ₹9,500/night",
            "features": ["Sea-facing rooms", "Dehumidified interiors", "Beach access",
                         "Cooling mist fans", "Light tropical menu"],
            "why_recommended": "Coastal breeze and dehumidified rooms combat humid weather",
            "amenities": "🌊 Beach | 🌬️ Sea Breeze | 🐚 Tropical | ❄️ Cool Interiors"
        },
    ],
}


def suggest_hotels(weather_data: dict) -> list:
    """
    Return a list of suggested hotels based on weather type.

    Args:
        weather_data (dict): Processed weather information

    Returns:
        list: List of hotel recommendation dicts
    """
    weather_type = weather_data.get("weather_type", "Mild")
    hotels = HOTEL_DATABASE.get(weather_type, HOTEL_DATABASE["Mild"])
    return hotels
