# 🌤️ AccuWeather Telegram Bot

A Telegram bot that fetches real-time temperature data for any city by scraping [AccuWeather](https://www.accuweather.com/) using Selenium. Replies are written in Armenian.

## How It Works

1. User sends a city name to the bot.
2. The bot opens a headless-style Chrome session via Selenium.
3. It searches for the city on AccuWeather, opens the first matching result, and extracts the current temperature.
4. The bot replies with the temperature in Armenian.

## Tech Stack

- [pyTelegramBotAPI (telebot)](https://github.com/eternnoir/pyTelegramBotAPI) — Telegram bot framework
- [Selenium](https://www.selenium.dev/) — browser automation for scraping AccuWeather
- Google Chrome + ChromeDriver

## Requirements

- Python 3.8+
- Google Chrome installed
- ChromeDriver matching your Chrome version (or managed automatically via `webdriver-manager`, if you choose to add it)

### Python Dependencies

```
pip install pyTelegramBotAPI selenium
```

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/your-repo-name.git
   cd your-repo-name
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set your Telegram bot token as an environment variable (get one from [@BotFather](https://t.me/BotFather)):
   ```bash
   export TOKEN="your-telegram-bot-token"
   ```
   On Windows (PowerShell):
   ```powershell
   $env:TOKEN="your-telegram-bot-token"
   ```

   > ⚠️ **Never hardcode your bot token in the source code.** Always load it from an environment variable or a `.env` file that is excluded via `.gitignore`.

4. Run the bot:
   ```bash
   python bot.py
   ```

## Usage

Once running, open Telegram, find your bot, and send it any city name (e.g. `Yerevan`, `Paris`, `Moscow`). The bot will reply with the current temperature for that city.

## Notes & Limitations

- This bot relies on scraping AccuWeather's website via Selenium, so it may break if AccuWeather changes its page structure or adds stronger anti-bot measures.
- Each request opens a new Chrome browser instance, which is resource-intensive — consider reusing a single driver instance or switching to a weather API (e.g. OpenWeatherMap) for better performance and reliability.
- Add a `requirements.txt` file listing `pyTelegramBotAPI` and `selenium` so others can install dependencies easily.

MIT (or your license of choice)
