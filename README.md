# Telegram Bot - Google Sheets Integration

A Telegram bot that automatically saves incoming messages to a Google Sheets document with timestamps.

## Features

- Receives messages from Telegram users
- Automatically timestamps each message
- Saves messages to Google Sheets
- Real-time data logging

## Prerequisites

- Python 3.7+
- Google Cloud Platform account
- Telegram Bot Token
- Google Sheets API credentials

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Google Sheets Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google Sheets API
4. Create a service account and download `credentials.json`
5. Share your Google Sheet with the service account email

### 3. Telegram Bot Setup

1. Message [@BotFather](https://t.me/botfather) on Telegram
2. Create a new bot and get your bot token
3. Update the `TELEGRAM_BOT_TOKEN` in the code

### 4. Configuration

Update the following variables in `j.py`:
- `GOOGLE_SHEET_ID`: Your Google Sheet ID (found in the URL)
- `TELEGRAM_BOT_TOKEN`: Your bot token from BotFather

### 5. Run the Bot

```bash
python j.py
```

## File Structure

```
├── j.py                 # Main bot script
├── requirements.txt     # Python dependencies
├── credentials.json    # Google service account credentials (not in repo)
└── README.md          # This file
```

## Security Notes

- Never commit `credentials.json` to version control
- Keep your bot token private
- Use environment variables for production deployments

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).
