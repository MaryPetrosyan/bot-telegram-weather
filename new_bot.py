from telebot import TeleBot
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import traceback
import os

BOT_TOKEN = os.getenv("TOKEN")
bot = TeleBot(BOT_TOKEN)

def get_weather(city_name):

    chrome_options = Options()

    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    chrome_options.page_load_strategy = "eager"

    chrome_options.add_argument("--log-level=3")
    chrome_options.add_experimental_option(
        "excludeSwitches",
        ["enable-automation", "enable-logging"]
    )
    chrome_options.add_experimental_option(
        "useAutomationExtension",
        False
    )


    driver = webdriver.Chrome(options=chrome_options)

    wait = WebDriverWait(driver, 30)


    try:

        driver.delete_all_cookies()

        driver.get(
            "https://www.accuweather.com/"
        )


        # Cookies
        try:
            accept_btn = wait.until(
                EC.element_to_be_clickable(
                    (
                        By.ID,
                        "ketch-banner-button-primary"
                    )
                )
            )

            driver.execute_script(
                "arguments[0].click();",
                accept_btn
            )

            time.sleep(1)

        except:
            pass



        # Search input
        search_input = wait.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "input.search-input"
                )
            )
        )


        search_input.clear()

        search_input.send_keys(city_name)

        time.sleep(3)



        # First search result
        first_result = wait.until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    ".search-results .search-bar-result[data-link]"
                )
            )
        )


        link = first_result.get_attribute("data-link")

        print("DATA LINK:", link)


        print("DATA LINK:", link)


        if link.startswith("/"):
            link = (
                "https://www.accuweather.com"
                + link
            )


        driver.get(link)


        time.sleep(5)


        print(
            "CURRENT URL:",
            driver.current_url
        )


        # Temperature
        temp_element = wait.until(
            EC.visibility_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "a.cur-con-weather-card .temp"
                )
            )
        )


        temperature = temp_element.text.strip()


        print(
            "TEMPERATURE:",
            temperature
        )


        return (
            f"🌡️ {city_name} քաղաքում "
            f"ջերմաստիճանը այս պահին՝ "
            f"{temperature}"
        )



    except Exception as e:

        traceback.print_exc()

        return (
            f"❌ Չհաջողվեց գտնել {city_name}-ի եղանակը\n"
            f"{e}"
        )


    finally:

        driver.quit()



@bot.message_handler(
    func=lambda message: True
)
def handle_weather_request(message):

    city = message.text


    bot.reply_to(
        message,
        f"🔎 Փնտրում եմ {city}-ի եղանակը..."
    )


    result = get_weather(city)


    bot.reply_to(
        message,
        result
    )



if __name__ == "__main__":

    print(
        "Բոտը միացված է..."
    )

    bot.infinity_polling()