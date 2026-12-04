# TravelMate — AI Travel Assistant Telegram Bot

TravelMate is a Telegram chatbot powered by Google's Gemini API. Users can chat
with it to get travel ideas, itinerary drafts, approximate budgets, packing lists,
and general travel-preparation guidance.

## Features

- Telegram commands: `/start`, `/help`, `/myid`, and `/reset`
- AI-powered travel Q&A using Gemini
- Trip itinerary suggestions and approximate budget breakdowns
- Destination, local food, attraction, and packing suggestions
- Separate short-term conversation history for each Telegram user
- Friendly error handling and long-message splitting

## Important limitations

- This version is an **AI assistant**, not a booking system.
- It does not book flights, hotels, tickets, or visas.
- It does not check live prices, weather, opening hours, or availability.
- Conversation history is stored in memory and is cleared when the bot restarts.
- Users should verify current prices, travel rules, opening hours, and visa
  requirements with official sources.

## Project structure

```text
TravelMate/
├── bot.py
├── .env
├── .env.example
├── requirements.txt
└── README.md
```

## 1. Requirements

- Python 3.10 or newer
- A Telegram account
- A Telegram bot token from **@BotFather**
- A Gemini API key from **Google AI Studio**

## 2. Create the Telegram bot

1. Open Telegram and search for `@BotFather`.
2. Send `/newbot`.
3. Follow the instructions and choose a bot name and username.
4. Copy the bot token. Keep it private.

## 3. Get a Gemini API key

1. Open https://aistudio.google.com/app/apikey
2. Create an API key.
3. Copy it and keep it private.

## 4. Install dependencies

Open a terminal inside the project folder:

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell:**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

## 5. Configure environment variables

Copy `.env.example` to a new file named `.env`, then add your real keys:

```env
TELEGRAM_BOT_TOKEN=PASTE_YOUR_TELEGRAM_BOT_TOKEN
GEMINI_API_KEY=PASTE_YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-2.5-flash
```

Do not upload `.env` to GitHub. The `.gitignore` should include `.env` and `.venv/`.

If the selected Gemini model is unavailable for your API key, change
`GEMINI_MODEL` to a model currently listed as available in your Google AI Studio
account.

## 6. Run the bot

```bash
python bot.py
```

Open your bot in Telegram and press **Start**.

## 7. Example questions

- Plan a 2-day trip to Araku Valley from Rajahmundry for 3 people.
- Suggest a 3-day Goa itinerary under ₹12,000.
- What are some family-friendly places to visit in Andhra Pradesh?
- Make a packing checklist for a 5-day hill-station trip.
- Estimate food, transport, and stay costs for a weekend trip.

For better answers, include:
- Starting city
- Destination
- Travel dates or number of days
- Number of travellers
- Approximate total budget
- Interests (nature, beaches, history, food, adventure, etc.)

## Troubleshooting

**`TELEGRAM_BOT_TOKEN is missing`**  
Check that `.env` exists in the same folder as `bot.py` and that the variable
name is spelled correctly.

**`GEMINI_API_KEY is missing`**  
Add your Gemini API key to `.env`. Do not include quotation marks.

**AI request fails**  
Check your internet connection, Gemini API key, account quota, and model name.
The bot prints the detailed error in the terminal.

**Bot does not reply**  
Make sure `python bot.py` is still running and that you pressed Start in Telegram.

## Security

- Never share your Telegram bot token or Gemini API key.
- Never commit `.env` to a public repository.
- If a key is exposed, revoke it and generate a replacement.
