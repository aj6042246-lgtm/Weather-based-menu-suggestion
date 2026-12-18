"""
app.py - Flask Backend for Hotel & Menu Suggestion System Based on Weather
"""

import os
from flask import Flask, render_template, request, redirect, url_for, flash
from weather import get_weather_info
from hotel_suggester import suggest_hotels
from menu_suggester import suggest_menu

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "weather_hotel_menu_secret_key_12345")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        city = request.form.get("city", "").strip()
        if not city:
            flash("City name cannot be empty. Please enter a valid city.", "warning")
            return redirect(url_for("index"))
        return redirect(url_for("results", city=city))
    return render_template("index.html")

@app.route("/results")
def results():
    city = request.args.get("city", "").strip()
    if not city:
        return redirect(url_for("index"))
    
    # Fetch real-time weather info (will fall back to demo data automatically if API key fails or city not found)
    weather_data = get_weather_info(city)
    
    if not weather_data:
        flash(f"Could not retrieve weather data for '{city}'. Please try another city.", "danger")
        return redirect(url_for("index"))
    
    # Suggest hotels and menus based on weather condition
    hotels = suggest_hotels(weather_data)
    menu = suggest_menu(weather_data)
    
    # We can detect if we used real API or fallback demo data by checking weather.py logic
    # Note that weather.py prints to stdout, but we can pass it through cleanly.
    return render_template(
        "results.html",
        weather=weather_data,
        hotels=hotels,
        menu=menu,
        query_city=city
    )

@app.errorhandler(404)
def page_not_found(e):
    return render_template("index.html", error="Page not found. Redirected to home."), 404

if __name__ == "__main__":
    # Fetch port from environment or default to 5000
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
