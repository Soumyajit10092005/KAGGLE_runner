import os
import json
import telebot
from kaggle.api.kaggle_api_extended import KaggleApi

# Fetch variables securely from Render Environment
BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

def trigger_kaggle():
    print("🚀 Triggering Kaggle Notebook via API...")
    try:
        folder_path = "./my_kaggle_notebook"
        local_notebook = "updated-telebot-wan-vid (2).ipynb"
        
        # Clean file name for Kaggle API requirements
        target_notebook_filename = "notebook.ipynb"
        target_notebook_path = os.path.join(folder_path, target_notebook_filename)
        metadata_path = os.path.join(folder_path, "kernel-metadata.json")
        
        os.makedirs(folder_path, exist_ok=True)
        
        # Pull your notebook content safely
        if os.path.exists(local_notebook):
            print(f"✅ Found local notebook: {local_notebook}")
            with open(local_notebook, 'r', encoding='utf-8') as f:
                notebook_content = json.load(f)
        else:
            print("⚠️ Local notebook missing in workspace. Generating an execution placeholder.")
            notebook_content = {
                "cells": [{"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Run via Render API Deployment"]}],
                "metadata": {}, "nbformat": 4, "nbformat_minor": 2
            }

        with open(target_notebook_path, 'w', encoding='utf-8') as f:
            json.dump(notebook_content, f)
        
        # Build metadata configuration file dynamically
        metadata = {
            "id": "dcfsvfdvbgb/updated-telebot-wan-vid",
            "title": "updated-telebot-wan-vid",
            "code_file": target_notebook_filename,
            "language": "python",
            "kernel_type": "notebook",
            "is_private": "true",
            "enable_gpu": "true",
            "enable_tpu": "false",
            "enable_internet": "true",
            "dataset_sources": [],
            "competition_sources": [],
            "kernel_sources": []
        }
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f)

        # Authenticate with credentials stored securely in the system
        api = KaggleApi()
        api.authenticate()
        
        print("Pushing new version to Kaggle...")
        api.kernels_push(folder_path)
        return "✅ Success! Notebook execution initiated on Kaggle."
        
    except Exception as e:
        print("Error details:", str(e))
        return f"❌ Failed: {str(e)}"

@bot.message_handler(commands=['run'])
def start_execution(message):
    bot.reply_to(message, "🚀 **Starting Kaggle Notebook**\nPlease wait, communicating with API...")
    result = trigger_kaggle()
    bot.reply_to(message, result)

if __name__ == "__main__":
    print("🤖 Bot is starting up...")
    bot.infinity_polling()