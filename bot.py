import telebot
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)

print('bot created')


@bot.message_handler(commands=['start'])
def say_hello(message):
    bot.send_message(
        message.chat.id,
        text='Welcome to Movie Search Bot!\n\n'
             'Use these commands to search for movies:\n'
             '/movie_id [movie_id] - Search by ID\n'
             '/movie_name [movie_name] - Search by name\n'
             '/help - More information'
    )


@bot.message_handler(commands=['help'])
def support(message):
    bot.reply_to(
        message,
        'Bot Usage Guide:\n\n'
        'To search movie by ID:\n'
        '/movie_id 123\n\n'
        'To search movie by name:\n'
        '/movie_name The Matrix\n\n'
        'For more support contact @help'
    )


@bot.message_handler(commands=['movie_id'])
def search_by_id(message):
    try:
        command_parts = message.text.split(maxsplit=1)
        if len(command_parts) < 2:
            bot.reply_to(
                message,
                'Please enter movie ID.\n'
                'Example: /movie_id 123'
            )
            return

        movie_id = command_parts[1].strip()
        bot.send_chat_action(message.chat.id, 'typing')
        
        result = app_api.get_movie_info_by_id(movie_id)
        
        if result == 'ERROR':
            bot.reply_to(
                message,
                'Server error. Please try again.'
            )
        else:
            title, country, director, year, imdb_rate = result
            response_text = (
                f'Movie Information\n'
                f'------------------\n'
                f'Title: {title}\n'
                f'Country: {country}\n'
                f'Director: {director}\n'
                f'Year: {year}\n'
                f'IMDB Rating: {imdb_rate}'
            )
            bot.reply_to(message, response_text)
            
    except Exception as e:
        bot.reply_to(
            message,
            f'Error processing request: {str(e)}'
        )


@bot.message_handler(commands=['movie_name'])
def search_by_name(message):
    try:
        command_parts = message.text.split(maxsplit=1)
        if len(command_parts) < 2:
            bot.reply_to(
                message,
                'Please enter movie name.\n'
                'Example: /movie_name The Matrix'
            )
            return

        movie_name = command_parts[1].strip()
        bot.send_chat_action(message.chat.id, 'typing')
        
        result = app_api.get_movie_info_by_name(movie_name)
        
        if result == 'ERROR':
            bot.reply_to(
                message,
                'Server error. Please try again.'
            )
        else:
            title, country, year, imdb_rate = result
            response_text = (
                f'Movie Information\n'
                f'------------------\n'
                f'Title: {title}\n'
                f'Country: {country}\n'
                f'Year: {year}\n'
                f'IMDB Rating: {imdb_rate}'
            )
            bot.reply_to(message, response_text)
            
    except Exception as e:
        bot.reply_to(
            message,
            f'Error processing request: {str(e)}'
        )


@bot.message_handler(func=lambda message: True)
def handle_unknown(message):
    bot.reply_to(
        message,
        'Unknown command.\n'
        'Use /help to see available commands.'
    )


if __name__ == '__main__':
    bot.infinity_polling()