import requests
import logging
import time

# ---------- LOGGING SETUP ----------
logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ---------- BOT CONFIGURATION ----------
BOT_TOKEN = "8975060489:AAG7vgHShd0hb2VRusU8G_BqY3lUqOmACVE"
ALLOWED_GROUP_ID = -1003702520301  # Your group ID

# ---------- SIMPLE TELEGRAM BOT WRAPPER ----------
class SimpleTelegramBot:
    def __init__(self, token):
        self.token = token
        self.base_url = f"https://api.telegram.org/bot{token}"
        self.offset = 0
        
    def send_message(self, chat_id, text, parse_mode=None):
        url = f"{self.base_url}/sendMessage"
        data = {"chat_id": chat_id, "text": text}
        if parse_mode:
            data["parse_mode"] = parse_mode
        try:
            response = requests.post(url, json=data, timeout=10)
            return response.json()
        except Exception as e:
            logger.error(f"Send message error: {e}")
            return None
    
    def get_updates(self):
        url = f"{self.base_url}/getUpdates"
        params = {"offset": self.offset, "timeout": 30}
        try:
            response = requests.get(url, params=params, timeout=35)
            data = response.json()
            if data.get("ok"):
                updates = data.get("result", [])
                if updates:
                    self.offset = updates[-1]["update_id"] + 1
                return updates
        except Exception as e:
            logger.error(f"Get updates error: {e}")
        return []

# Initialize bot
bot = SimpleTelegramBot(BOT_TOKEN)

# ---------- COMMAND 1: /info ----------
def handle_info(chat_id, uid, from_user):
    """Fetch detailed account information from API"""
    api_url = f"https://ff-info.altalimul.online/accinfo?uid={uid}"
    
    try:
        response = requests.get(api_url, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        # Extract data from nested JSON structure
        basic = data.get("basicInfo", {})
        social = data.get("socialInfo", {})
        clan = data.get("clanBasicInfo", {})
        captain = data.get("captainBasicInfo", {})
        pet = data.get("petInfo", {})
        
        # Basic Info
        nickname = basic.get("nickname", "N/A")
        accountId = basic.get("accountId", uid)
        region = basic.get("region", "N/A")
        level = basic.get("level", "N/A")
        exp = basic.get("exp", "N/A")
        liked = basic.get("liked", "N/A")
        title = basic.get("title", "N/A")
        signature = social.get("signature", "N/A")
        
        # Account Statistics
        releaseVersion = basic.get("releaseVersion", "N/A")
        createAt = basic.get("createAt", "N/A")
        lastLoginAt = basic.get("lastLoginAt", "N/A")
        
        # Social Info
        badgeCnt = basic.get("badgeCnt", "N/A")
        avatarId = basic.get("headPic", "N/A")
        gender = social.get("gender", "N/A").replace("Gender_", "")
        weaponSkinShows = ", ".join(str(w) for w in basic.get("weaponSkinShows", []))
        
        # Pet Info
        pet_level = pet.get("level", "N/A")
        pet_exp = pet.get("exp", "N/A")
        pet_id = pet.get("id", "N/A")
        
        # Guild Info
        clanName = clan.get("clanName", "N/A") if clan else "N/A"
        clanId = clan.get("clanId", "N/A") if clan else "N/A"
        clanLevel = clan.get("clanLevel", "N/A") if clan else "N/A"
        capacity = clan.get("capacity", "N/A") if clan else "N/A"
        memberNum = clan.get("memberNum", "N/A") if clan else "N/A"
        
        # Captain Info
        captain_nickname = captain.get("nickname", "N/A") if captain else "N/A"
        captain_uid = captain.get("accountId", "N/A") if captain else "N/A"
        captain_level = captain.get("level", "N/A") if captain else "N/A"
        captain_exp = captain.get("exp", "N/A") if captain else "N/A"
        captain_title = captain.get("title", "N/A") if captain else "N/A"
        
        # Format the message with bold text
        message = (
            f"┌──────────────────\n"
            f"├ 👤 ᴀᴄᴄᴏᴜɴᴛ ɪɴꜰᴏʀᴍᴀᴛɪᴏɴ\n"
            f"├──────────────────\n"
            f"├ ɴᴀᴍᴇ: {nickname}\n"
            f"├ ᴜɪᴅ: {accountId}\n"
            f"├ ʀᴇɢɪᴏɴ: {region}\n"
            f"├ ʟᴇᴠᴇʟ: {level}\n"
            f"├ ᴇxᴘ: {exp}\n"
            f"├ ʟɪᴋᴇs: {liked}\n"
            f"├ ᴛɪᴛʟᴇ: {title}\n"
            f"├ sɪɢɴᴀᴛᴜʀᴇ: {signature}\n"
            f"├──────────────────\n"
            f"├ 🫧 ᴀᴄᴄᴏᴜɴᴛ sᴛᴀᴛɪsᴛɪᴄs\n"
            f"├──────────────────\n"
            f"├ ɢᴀᴍᴇ ᴠᴇʀsɪᴏɴ: {releaseVersion}\n"
            f"├ ᴄʀᴇᴀᴛᴇᴅ: {createAt}\n"
            f"├ ʟᴀsᴛ ʟᴏɢɪɴ: {lastLoginAt}\n"
            f"├──────────────────\n"
            f"├ 🍟 sᴏᴄɪᴀʟ ɪɴꜰᴏ\n"
            f"├──────────────────\n"
            f"├ ʙᴀᴅɢᴇ ᴄᴏᴜɴᴛ: {badgeCnt}\n"
            f"├ ᴀᴠᴀᴛᴀʀ: {avatarId}\n"
            f"├ ɢᴇɴᴅᴇʀ: {gender}\n"
            f"├ ᴡᴇᴀᴘᴏɴ ɴᴀᴍᴇs: {weaponSkinShows}\n"
            f"├──────────────────\n"
            f"├ 🐾 ᴘᴇᴛ ɪɴꜰᴏʀᴍᴀᴛɪᴏɴ\n"
            f"├──────────────────\n"
            f"├ ʟᴇᴠᴇʟ: {pet_level}\n"
            f"├ ᴇxᴘ: {pet_exp}\n"
            f"├ ɪᴅ: {pet_id}\n"
            f"├──────────────────\n"
            f"├ 🏰 ɢᴜɪʟᴅ ɪɴꜰᴏʀᴍᴀᴛɪᴏɴ\n"
            f"├──────────────────\n"
            f"├ ɴᴀᴍᴇ: {clanName}\n"
            f"├ ɢᴜɪʟᴅ ɪᴅ: {clanId}\n"
            f"├ ʟᴇᴠᴇʟ: {clanLevel}\n"
            f"├ ᴍᴇᴍʙᴇʀs: {memberNum}/{capacity}\n"
            f"├──────────────────\n"
            f"├ 👨‍✈️ ᴄᴀᴘᴛᴀɪɴ ɪɴꜰᴏʀᴍᴀᴛɪᴏɴ\n"
            f"├──────────────────\n"
            f"├ ɴᴀᴍᴇ: {captain_nickname}\n"
            f"├ ᴜɪᴅ: {captain_uid}\n"
            f"├ ʟᴇᴠᴇʟ: {captain_level}\n"
            f"├ ᴇxᴘ: {captain_exp}\n"
            f"├ ᴛɪᴛʟᴇ: {captain_title}\n"
            f"└──────────────────"
        )
        bot.send_message(chat_id, f"<b>{message}</b>", parse_mode="HTML")
        
    except requests.exceptions.RequestException as e:
        logger.error(f"API error in /info: {e}")
        bot.send_message(chat_id, "❌ Failed to fetch account info. API may be down.")
    except Exception as e:
        logger.exception("Unexpected error in /info")
        bot.send_message(chat_id, "❌ An error occurred while processing.")

# ---------- COMMAND 2: /check (WITH EXACT FORMAT YOU WANT) ----------
def handle_check(chat_id, uid, from_user):
    """Fetch basic account information from API - Exact format as requested"""
    api_url = f"https://ff-info.altalimul.online/info?uid={uid}"
    
    try:
        response = requests.get(api_url, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        # Extract data directly from response (no nesting)
        name = data.get("name", "N/A")
        level = data.get("level", "N/A")
        region = data.get("region", "N/A")
        likes = data.get("likes", "N/A")
        
        # Get the name of person who issued the command
        ordered_by = from_user.get("first_name", "")
        if from_user.get("last_name"):
            ordered_by += f" {from_user['last_name']}"
        if not ordered_by.strip():
            ordered_by = from_user.get("username", "User")
        
        # Format the message EXACTLY as you requested
        message = f"""╭───────────────────────╮
│ NAME       : {name}
│ LEVEL      : {level}
│ UID        : {uid}
│ REGION     : {region}
│ Likes      : {likes}
│ Ordered By : {ordered_by}
╰───────────────────────╯
✦⃝★ Supported By : Symoon ✿𓆩"""
        
        bot.send_message(chat_id, message)
        
    except requests.exceptions.RequestException as e:
        logger.error(f"API error in /check: {e}")
        bot.send_message(chat_id, "❌ Failed to fetch info. API may be down.")
    except Exception as e:
        logger.error(f"Check error: {e}")
        bot.send_message(chat_id, "❌ An error occurred while processing.")

# ---------- COMMAND 3: /id ----------
def handle_id(chat_id, user_id, group_id):
    """Show user ID and group ID"""
    reply = f"YOUR ID: {user_id}\nGROUP ID: {group_id}"
    bot.send_message(chat_id, reply)

# ---------- MESSAGE PROCESSING ----------
def process_message(message):
    """Process incoming messages and route commands"""
    chat_id = message.get("chat", {}).get("id")
    chat_type = message.get("chat", {}).get("type")
    text = message.get("text", "")
    from_user = message.get("from", {})
    user_id = from_user.get("id")
    
    # Check if message is from allowed group
    if chat_type not in ["group", "supergroup"]:
        return
    
    if chat_id != ALLOWED_GROUP_ID:
        bot.send_message(chat_id, "❌ This bot works only in its specific group.")
        return
    
    # Handle commands
    if text.startswith("/info"):
        parts = text.split()
        if len(parts) < 2:
            bot.send_message(chat_id, "⚠️ Usage: `/info {UId}`", parse_mode="Markdown")
            return
        uid = parts[1]
        handle_info(chat_id, uid, from_user)
        
    elif text.startswith("/check"):
        parts = text.split()
        if len(parts) < 2:
            bot.send_message(chat_id, "⚠️ Usage: `/check {UId}`", parse_mode="Markdown")
            return
        uid = parts[1]
        handle_check(chat_id, uid, from_user)
        
    elif text.startswith("/id"):
        handle_id(chat_id, user_id, chat_id)

# ---------- MAIN FUNCTION ----------
def main():
    """Main bot loop"""
    logger.info("=" * 50)
    logger.info("🤖 Bot Started Successfully!")
    logger.info(f"📌 Bot Token: {BOT_TOKEN[:10]}...")
    logger.info(f"👥 Allowed Group ID: {ALLOWED_GROUP_ID}")
    logger.info("📝 Commands: /info, /check, /id")
    logger.info("=" * 50)
    
    while True:
        try:
            updates = bot.get_updates()
            for update in updates:
                if "message" in update:
                    process_message(update["message"])
        except KeyboardInterrupt:
            logger.info("🛑 Bot stopped by user")
            break
        except Exception as e:
            logger.error(f"Main loop error: {e}")
            time.sleep(5)

# ---------- ENTRY POINT ----------
if __name__ == "__main__":
    main()