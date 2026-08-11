from pyrogram import Client , filters
from pyrogram.types import ReplyKeyboardMarkup
from pyromod import Client , Message
import sqlite3
import random

api_id = 14828457
api_hash = "4cdb025288d4cb3e8c336d62f8df8db0"
token = "6476470557:AAHlMYIC1yrm0CDRocxfziwbFXH0-k7nAIc"



admins = [1338404809,6865077973,5396196592]
channelid = -1002090528662
force_channel = -1002042841943
speech_channel = -1002063366066
cc = -1002028071592
bot_situation = {"bot":"active"}


muslim_photos = ["https://imgurl.ir/uploads/n9599_IMG_20240329_204727_292.jpg",
                "https://imgurl.ir/uploads/q137617_IMG_20240329_204727_305.jpg",
                "https://imgurl.ir/uploads/e30053_IMG_20240329_204727_516.jpg",
                "https://imgurl.ir/uploads/r77444_IMG_20240329_204727_551.jpg",
                "https://imgurl.ir/uploads/g49196_IMG_20240329_204727_932.jpg",
                "https://imgurl.ir/uploads/j725478_IMG_20240329_204728_208.jpg"]

christian_photos = ["https://imgurl.ir/uploads/s963846_IMG_20240329_204418_022.jpg",
                    "https://imgurl.ir/uploads/b026687_IMG_20240329_204418_042.jpg",
                    "https://imgurl.ir/uploads/x290346_IMG_20240329_204418_156.jpg",
                    "https://imgurl.ir/uploads/k689089_IMG_20240329_204418_336.jpg",
                    "https://imgurl.ir/uploads/h905414_IMG_20240329_204418_786.jpg"]

sea_photos = ["https://imgurl.ir/uploads/v654610_IMG_20240329_204822_865.jpg",
            "https://imgurl.ir/uploads/l162683_IMG_20240329_204823_234.jpg",
            "https://imgurl.ir/uploads/j872113_IMG_20240329_204823_275.jpg",
            "https://imgurl.ir/uploads/q436561_IMG_20240329_204823_510.jpg"]



app = Client("Crusades",api_hash=api_hash,api_id=api_id,bot_token=token)


def db_setup():
    conn = sqlite3.connect("crusades.db")
    cur = conn.cursor()
    cmd = """CREATE TABLE IF NOT EXISTS players(numid INTEGER,side TEXT,country TEXT, castle TEXT)"""
    cur.execute(cmd)
    conn.commit()
    cur.close()
    conn.close()

def addplayer(numid,side,country,castle):
    conn = sqlite3.connect("crusades.db")
    cur = conn.cursor()
    cmd = """INSERT INTO players(numid , side ,country , castle) VALUES(?,?,?,?)"""
    argss = (numid , side , country ,castle)
    cur.execute(cmd,argss)
    conn.commit()
    cur.close()
    conn.close()

def selectplayer(numid):
    conn = sqlite3.connect("crusades.db")
    cur = conn.cursor()
    cmd = """SELECT side , country , castle FROM players WHERE numid=(?)"""
    argss = (numid,)
    cur.execute(cmd,argss)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result

def deleteplayer(numid):
    conn = sqlite3.connect("crusades.db")
    cur = conn.cursor()
    cmd = """DELETE side , country , castle FROM players WHERE numid=(?)"""
    argss = (numid,)
    cur.execute(cmd,argss)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result



reply_admin = ReplyKeyboardMarkup([["افزودن پلیر","حذف پلیر"],["خاموش کردن بات","روشن کردن بات","وضعیت آنلاین بودن بات"]],resize_keyboard=True)
reply_main = ReplyKeyboardMarkup([["محاصره\U0001F6E1","لشکرکشی\U0001F482"],["لغو لشکرکشی\U0001FA93"],["دستور حمله\U00002694","بیانیه\U0001F58B"]],resize_keyboard=True)
reply_kind = ReplyKeyboardMarkup([["زمینی","دریایی"]],resize_keyboard=True)
reply_confrim = ReplyKeyboardMarkup([["تایید","لغو"]],resize_keyboard=True)
reply_side = ReplyKeyboardMarkup([["muslim","christian"]],resize_keyboard=True)



@app.on_message(filters.command("start"))
async def handle_start(_,message):
    chat = message.chat
    if chat.id in admins:
        await message.reply("چه کاری میتونم برات انجام بدم؟",reply_markup = reply_admin)
    else:
        try:
            result = selectplayer(chat.id)
            country = result[0][1]
            await message.reply("چه کاری برات انجام بدم فرمانده؟",reply_markup = reply_main)
        except:
            await message.reply("شما اجازه استفاده از بات را ندارید")



#players command
@app.on_message(filters.regex("لشکرکشی\U0001F482"))
async def handle_camp(_,message):
    if bot_situation["bot"] == "active":
        chat = message.chat
        username = chat.username
        kind = await chat.ask("نوع لشکرکشی را انتخاب کنید",reply_markup = reply_kind)
        if kind.text.startswith("زمینی"):
            strong_raw = await chat.ask("آمار نیروهای خود را وارد کنید")
            strong = strong_raw.text
            origin_raw = await chat.ask("نام قلعه مبدا را وارد کنید")
            origin = origin_raw.text
            des_country_raw = await chat.ask("نام امپراطوری مقصد را وارد کنید")
            des_country = des_country_raw.text
            destination_raw = await chat.ask("نام قلعه مقصد را وارد کنید")
            destination = destination_raw.text
            time_raw = await chat.ask("زمان رسیدن خود را وارد کنید")
            time = time_raw.text
            result = selectplayer(chat.id)
            side = result[0][0]
            country = result[0][1]
            confrim = await chat.ask(f"""آیا اطلاعات زیر را تایید می‌کنید؟\nنام امپراطوری:{country}\nقلعه مبدا:{origin}\nامپراطوری مقصد:{des_country}\n قلعه مقصد:{destination}\nزمان رسیدن:{time}\nآمار نیروها:{strong} """,reply_markup = reply_confrim)
            if confrim.text == "تایید":
                form = f"""**لشکریان قلعه ({origin}) در امپراطور ({country}) به سمت قلعه ({destination}) از امپراطوری ({des_country})حرکت کردند\n\nفرمانده این عملیات:@{username}\n\nزمان رسیدن: {time}**"""
                force_from = f"قلعه ({origin})\n\nآمار نیروهایی که به سمت قلعه ({destination}) در امپراطوری ({des_country}) رفتند:\n{strong}"
                if side == "muslim":
                    await app.send_photo(channelid,random.choice(muslim_photos),form)
                elif side == "christian":
                    await app.send_photo(channelid,random.choice(christian_photos),form)
                await app.send_message(force_channel,force_from)
                await message.reply("لشکرکشی با موفقیت انجام شد",reply_markup =  reply_main)
            elif confrim.text == "لغو":
                await message.reply("عملیات مورد نظر لغو شد",reply_markup =  reply_main)
            else:
                await message.reply("دستور اشتباه وارد شده است",reply_markup = reply_main)


        elif kind.text.startswith("دریایی"):
            strong_raw = await chat.ask("آمار نیروهای خود را وارد کنید")
            strong = strong_raw.text
            origin_raw = await chat.ask("نام بندر مبدا را وارد کنید")
            origin = origin_raw.text
            des_country_raw = await chat.ask("نام امپراطوری مقصد را وارد کنید")
            des_country = des_country_raw.text
            destination_raw = await chat.ask("نام بندر مقصد را وارد کنید")
            destination = destination_raw.text
            time_raw = await chat.ask("زمان رسیدن خود را وارد کنید")
            time = time_raw.text
            result = selectplayer(chat.id)
            side = result[0][0]
            country = result[0][1]
            confrim = await chat.ask(f"""آیا اطلاعات زیر را تایید می‌کنید؟\nنام امپراطوری:{country}\nبندر مبدا:{origin}\nامپراطوری مقصد:{des_country}\nبندر مقصد:{destination}\nزمان رسیدن: {time}\nآمار نیروها:{strong} """,reply_markup = reply_confrim)
            if confrim.text == "تایید":
                form = f"""**نیروهای دریایی قلعه ({origin}) در امپراطوری ({country}) به سمت بندر ({destination}) در امپراطوری ({des_country})حرکت کردند\n\nفرمانده این عملیات:@{username}\n\nزمان رسیدن: {time}**"""
                force_from = f"قلعه ({origin})\n\nآمار نیروهایی که به سمت بندر ({destination}) در امپراطوری ({des_country}) رفتند:\n{strong}"
                await app.send_photo(channelid,random.choice(sea_photos),form)
                await app.send_message(force_channel,force_from)
                await message.reply("لشکرکشی با موفقیت انجام شد",reply_markup =  reply_main)
            elif confrim.text == "لغو":
                await message.reply("عملیات مورد نظر لغو شد")
            else:
                await message.reply("دستور اشتباه وارد شده است",reply_markup = reply_main)

        else:
            await message.reply("دستور اشتباه وارد شده است",reply_markup = reply_main)


#seige command
@app.on_message(filters.regex("محاصره\U0001F6E1"))
async def handle_seige(_,message):
    if bot_situation["bot"] == "active":
        chat = message.chat
        camp_raw = await chat.ask("پیام لشکرکشی خود را از چنل اصلی فوروارد کنید")
        if camp_raw.forward_from_chat:
            camp_id = camp_raw.forward_from_message_id
            await app.send_message(channelid,"**دستور محاصره صادر شد**",reply_to_message_id=camp_id)
            await message.reply("دستور محاصره با موفقیت صادر شد",reply_markup = reply_main)
        else:
            await message.reply("پیام نادرست ارسال شده است")


#attack command
@app.on_message(filters.regex("دستور حمله\U00002694"))
async def handle_attack(_,message):
    if bot_situation["bot"] == "active":
        chat = message.chat
        camp_raw = await chat.ask("پیام لشکرکشی خود را از چنل اصلی فوروارد کنید")
        if camp_raw.forward_from_chat:
            camp_id = camp_raw.forward_from_message_id
            await app.send_message(channelid,"**دستور حمله صادر شد**",reply_to_message_id=camp_id)
            await message.reply("دستور حمله با موفقیت صادر شد",reply_markup = reply_main)
        else:
            await message.reply("پیام نادرست ارسال شده است")

#speech command
@app.on_message(filters.regex("بیانیه\U0001F58B"))
async def handle_speech(_,message):
    if bot_situation["bot"] == "active":
        chat = message.chat
        username = message.chat.username
        chatid = message.chat.id
        photoid_raw = await chat.ask("عکس پرچم کشور خود را ارسال کنید")
        castle_raw = await chat.ask("نام قلعه خود را وارد کنید") 
        origin = castle_raw.text
        photoid = photoid_raw.photo.file_id
        result = selectplayer(chatid)
        country = result[0][1]
        speech = await chat.ask("متن بیانیه خود را وارد کنید")
        await app.send_photo(chatid,photoid,speech.text)
        confrim = await chat.ask("آیا بیانیه خود را تایید می‌کنید؟",reply_markup = reply_confrim)
        if confrim.text.startswith("تایید"):
            form = f"**\U0001F310بیانیه قلعه ({origin}) در امپراطوری ({country})**"+f"\n\n\U0001F536متن بیانیه: {speech.text}"+f"**\n\n\U0001F6E1فرمانده:@{username}**"
            await app.send_photo(speech_channel,photoid,form)
            await message.reply("بیانیه با موفقیت ارسال شد",reply_markup = reply_main)

@app.on_message(filters.regex("لغو لشکرکشی\U0001FA93"))
async def handle_cancel(_,message):
    chat = message.chat
    camp_raw = await chat.ask("لشکرکشی که قصد لغو آن را دارید فوروارد کنید")
    if camp_raw.forward_from_chat:
        camp_id = camp_raw.forward_from_message_id
        await app.send_message(channelid,"**لشکرکشی لغو شد**",reply_to_message_id=camp_id)
        await message.reply("لشکرکشی با موفقیت لغو شد",reply_markup = reply_main)
    else:
        await message.reply("پیام نادرست ارسال شده است")


@app.on_message(filters.regex("افزودن پلیر"))
async def handle_addplayer(_,message):
    chat = message.chat
    playerid_raw = await chat.ask("آیدی عددی پلیر را وارد کنید")
    playerid = playerid_raw.text
    side_raw = await chat.ask("ساید پلیر را انتخاب کنید",reply_markup = reply_side)
    side = side_raw.text
    country_raw = await chat.ask("نام کشور پلیر را وارد کنید")
    country = country_raw.text
    castle_raw = await chat.ask('نام قلعه پلیر را وارد کنید')
    castle = castle_raw.text
    confrim = await chat.ask(f"""آیا اطلاعات زیر را تایید می‌کنید؟\nآیدی عددی پلیر:{playerid}\nساید پلیر:{side}\nکشور یا امپراطوری:{country}\nقلعه:{castle}""",reply_markup = reply_confrim)
    if confrim.text.startswith("تایید"):
        addplayer(playerid,side,country,castle)
        await message.reply("پلیر با موفقیت به بات اضافه شد",reply_markup = reply_admin)
    elif confrim.text.startswith("لغو"):
        await message.reply("عملیات مورد نظر لغو شد",reply_markup = reply_admin)


@app.on_message(filters.regex("حذف پلیر"))
async def handle_delete(_,message):
    chat = message.chat
    playerid_raw = await chat.ask("آیدی عددی پلیر را وارد کنید")
    deleteplayer(playerid)
    playerid = playerid_raw.text
    await message.reply("پلیر مورد نظر از ربات حذف شد", reply_markup = reply_admin)

@app.on_message(filters.regex("وضعیت آنلاین بودن بات"))
async def handle_situation(_,message):
    bot = bot_situation["bot"]
    await message.reply(f"bot is {bot}",reply_markup = reply_admin)

@app.on_message(filters.regex("خاموش کردن بات"))
async def handle_turnoff(_,message):
    bot_situation["bot"] = "inactive"
    await message.reply("بات غیرفعال شد",reply_markup = reply_admin)

@app.on_message(filters.regex("روشن کردن بات"))
async def handle_turnon(_,message):
    bot_situation["bot"] = "active"
    await message.reply("بات فعال شد",reply_markup = reply_admin)







db_setup()
app.run()