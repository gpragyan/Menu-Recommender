# Multi-Cuisine Menu Recommender

A simple program that lets you choose dishes based on your preference, cuisine choice, and taste with optional customization.

## How It Works

The program asks the user a few questions and then recommends 2-3 dishes that match what you're craving for.

1. **Food Preference** — Veg / Non-Veg / Vegan
2. **Cuisine** — Indian / Nepali / Continental
3. **Taste** — options change depending on cuisine and food preference
4. **Customization** (optional)

## Structure

- `menu_data.py` — holds all the raw data
- `recommender.py` — contains functions that ask the user questions, validate answers, and pick recommendations
- `main.py` — ties everything together and controls the order things happen in

## Requirements

Python 3.7 or higher (no external libraries needed — only uses Python's built-in `random` module)
