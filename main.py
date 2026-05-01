


from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler
import os

BOT_TOKEN = os.getenv("8660403095:AAFM-8b-Fk0_Fp8-eZXZb5NtHVmhEWs-b6g")

CHANNELS = ["@FreeGames_X", "@pcgame07"]
PRIVATE_LINK = "https://t.me/+SgntKnMEV544ZTM1"

async def is_joined(context, user_id):
    for channel in CHANNELS:
        try:
            member = await context.bot.get_chat_member(channel, user_id)
            if member.status not in ["member", "administrator", "creator"]:
                return False
        except:
            return False
    return True

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if await is_joined(context, user_id):
        await update.message.reply_text(f"🔓 Access granted:\n{PRIVATE_LINK}")
    else:
        buttons = []
        for ch in CHANNELS:
            buttons.append([InlineKeyboardButton(f"Join {ch}", url=f"https://t.me/{ch[1:]}")])

        buttons.append([InlineKeyboardButton("✅ Verify", callback_data="verify")])

        await update.message.reply_text(
            "🔒 Join all channels then click Verify",
            reply_markup=InlineKeyboardMarkup(buttons)
        )

async def verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    if await is_joined(context, user_id):
        await query.message.edit_text(f"✅ Verified!\n\n{PRIVATE_LINK}")
    else:
        await query.answer("❌ Join all channels first!", show_alert=True)

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(verify, pattern="verify"))

app.run_polling()
