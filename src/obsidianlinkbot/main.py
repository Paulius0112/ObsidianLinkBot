from obsidianlinkbot.config import Settings, ObsidianBotCfg, TelegramCfg
from obsidianlinkbot.parser import parse
from obsidianlinkbot.markdown import generate_markdown
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, CallbackContext
import tomli
import logging


logging.basicConfig(
    level=logging.WARNING)

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def main():
    logger.info("Loading settings")
    s = Settings()

    with open(s.config_path, "rb") as fd:
        data = tomli.load(fd)

    cfg = ObsidianBotCfg(**data["obsidian"])
    telegram_cfg = TelegramCfg(**data.get("telegram", {}))

    app = ApplicationBuilder().token(s.telegram_bot_token).build()
    app.bot_data["cfg"] = cfg
    app.bot_data["telegram_cfg"] = telegram_cfg

    app.add_handler(CommandHandler("start", handle_start))
    app.add_handler(MessageHandler(filters=filters.Entity("url"), callback=handle_message))

    logger.info("Bot started")
    app.run_polling()
    logger.info("Bot stopped")


async def handle_start(update: Update, ctx: CallbackContext):
    await update.message.reply_text(
        "Hi! Send me a link to any article and I'll save it as a markdown note in your Obsidian vault."
    )


async def handle_message(update: Update, ctx: CallbackContext):
    allowed = ctx.bot_data["telegram_cfg"].allowed_users
    if allowed and update.message.from_user.id not in allowed:
        logger.warning(f"Unauthorized user: {update.message.from_user.id}")
        await update.message.reply_text("You are not authorized to use this bot.")
        return

    try:
        entities = update.message.parse_entities(types=["url"])
        link = list(entities.values())[0]

        logger.debug(f"Link detected: {link}")

        article = parse(link)
        logger.info(f"Extracted title {article.title}")

        generate_markdown(article, path=ctx.bot_data["cfg"].vault_path)

        await update.message.reply_text(text="Saved to markdown!")
    except Exception as e:
        logger.error(f"Failed processing message: {e}", exc_info=True)
        await update.message.reply_text(text="Failed to save to markdown!")


if __name__ == "__main__":
    main()


