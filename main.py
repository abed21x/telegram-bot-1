import hashlib
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram.error import BadRequest

BOT_TOKEN = "8337748020:AAEDAyohQtG4wsNc-PgGCmGvUrwm70RTyZ8"

# Authorized user IDs
AUTHORIZED_USERS = [7872179215,8342433988,8078868638,7516373298,8197179884,7561968133,8452457086]

# Secret salt to match with your software
SECRET_SALT = "MY_ADMIN_SECRET_99"

# Required Channel Username
REQUIRED_CHANNEL = "@facebookxmining"

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# --- Membership Check Function (Channel Only) ---
async def check_membership(user_id: int, context: ContextTypes.DEFAULT_TYPE) -> bool:
    """Checks if a user is a member of the required channel."""
    try:
        # Check Channel Membership
        member = await context.bot.get_chat_member(chat_id=REQUIRED_CHANNEL, user_id=user_id)

        # Allowed statuses
        allowed_statuses = ['member', 'administrator', 'creator']

        if member.status in allowed_statuses:
            return True
        return False
    except BadRequest:
        # User not found in channel
        return False
    except Exception as e:
        logging.error(f"Error checking membership: {e}")
        return False

# --- Activation code generation function ---
def generate_activation_code(request_key: str) -> str:
    combined = request_key.strip().upper() + SECRET_SALT
    activation_hash = hashlib.sha256(combined.encode()).hexdigest()
    return activation_hash[:12].upper()

# --- Command handler ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    # 1. Check if user is in Channel
    is_member = await check_membership(user_id, context)
    if not is_member:
        await update.message.reply_text(
            f"🚫 **Access Restricted!**\n\n"
            f"You must join our Telegram channel to use this bot:\n"
            f"📢 Channel: {REQUIRED_CHANNEL}\n\n"
            "After joining, type /start again.",
            parse_mode='Markdown'
        )
        return

    # 2. Check Authorization
    if user_id in AUTHORIZED_USERS:
        await update.message.reply_text(
            "👋 Welcome\n\n"
            "Send your activation Key.\n"
            "for Get Activation Code."
        )
    else:
        await update.message.reply_text(
            f"⚠️ Access Denied!\n\n"
            f"You are not Purchase FACEBOOK RECOVERY HYPER TOOLS Subscription.\n\n"
            f"Your ID: `{user_id}`\n\n"
            "Give this ID to the admin @abed09z to get permission.\nJoin for Get more update @fbrecoverhypertools ",
            parse_mode='Markdown'
        )

# --- Message handler ---
async def handle_key(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    # 1. Check Membership before processing key
    is_member = await check_membership(user_id, context)
    if not is_member:
        await update.message.reply_text(
            f"🚫 Access Denied! Please join {REQUIRED_CHANNEL} first."
        )
        return

    # 2. Check Authorization
    if user_id not in AUTHORIZED_USERS:
        await update.message.reply_text("Sorry, You are not Purchase FB RECOVER HYPER TOOLS subscription. \n\nPlease contact with Admin @abed09z")
        return

    user_input = update.message.text.strip()

    # Validate 20-character request key
    if len(user_input) == 20:
        activation_code = generate_activation_code(user_input)
        response_msg = (
            f"✅ **Activation Code **\n\n"
            f"🔑 Request Key: `{user_input}`\n"
            f"🚀 Activation Code: `{activation_code}`\n\n"
            "Join for get more update @fbrecoverhypertools"
        )
        await update.message.reply_text(response_msg, parse_mode='Markdown')
    else:
        await update.message.reply_text(
            "❌ Invalid key! Please check and try again."
        )

# --- Main function ---
def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_key))

    print("🤖 Bot is running (Channel Check Only)...")
    application.run_polling()

if __name__ == "__main__":
    main()
