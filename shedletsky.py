import discord
from discord.ext import commands
import os

# ═══════════════════════════════════════════
# 🔴 الإعدادات
# ═══════════════════════════════════════════

# ⚠️ حط توكن البوت حقك هنا
TOKEN = os.getenv("TOKEN")
WELCOME_CHANNEL = "welcome-and-greet"

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# ═══════════════════════════════════════════
# 🤖 الأحداث
# ═══════════════════════════════════════════

@bot.event
async def on_ready():
    print(f"\n🎩 شيدليتسكي جاهز: {bot.user}")
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="يراقب البوابات 🚪"))

# 📥 الترحيب (زي ما هو)
@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name=WELCOME_CHANNEL)
    if channel:
        embed = discord.Embed(
            description=f"ارحببببببب {member.mention} منور/ه للسيرفر D:\n\nنتمنى لك وقتاً ممتعاً معنا! 🎉",
            color=discord.Color.from_rgb(255, 215, 0) # لون ذهبي
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        await channel.send(embed=embed)

# 📤 الوداع (تم التعديل)
@bot.event
async def on_member_remove(member):
    channel = discord.utils.get(member.guild.text_channels, name=WELCOME_CHANNEL)
    if channel:
        embed = discord.Embed(
            description=f"الله يوفقك و ييسر وضعك يا برو نتمنى رجوعك🍗 {member.mention}",
            color=discord.Color.dark_red()
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        await channel.send(embed=embed)

# ✅ أمر /ping
@bot.tree.command(name="ping", description="يتأكد إذا البوت شغال")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"🏓 Pong! شيدليتسكي شغال.")

if __name__ == "__main__":
    bot.run(TOKEN)
