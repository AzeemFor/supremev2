import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.guilds = True
intents.guild_messages = True

bot = commands.Bot(command_prefix=".", intents=intents)

# Define categories and channels with emojis BEFORE text
server_structure = {
    "【👋】 hello/bye": ["【✨】 welcome", "【🌙】 byee"],
    "【📌】 Important": ["【📢】 Announcements", "【🆕】 Server Updates", "【📖】 Rules", "【⚠️】 Admin Abuse"],
    "【🛠️】 Support": ["【🤝】 MiddleMan Ticket", "【🚨】 Scammer Report"],
    "【💬】 general": ["【🗨️】 chat", "【⌨️】 commands", "【🎲】 off topic", "【😂】 memes", "【❓】 questions", "【💡】 suggestions", "【⭐】 vouches"],
    "【💰】 trading": ["【💎】 trade chat", "【💎】 trade chat2", "【💎】 trade chat3"]
}

# Roles with fancy names, star emojis, and colors
roles_data = [
    ("🌟 Founderini Founder", discord.Colour.dark_gold(), ["administrator"]),
    ("✨ Co Founderini", discord.Colour.gold(), ["manage_guild", "manage_roles", "manage_channels"]),
    ("⭐ Head Admin", discord.Colour.blue(), ["manage_messages", "kick_members", "ban_members", "manage_channels"]),
    ("💫 Trial Head Admin", discord.Colour.teal(), ["manage_messages", "kick_members"]),
    ("🌠 Admin", discord.Colour.green(), ["manage_messages", "mute_members", "deafen_members", "move_members"]),
    ("🌌 Trial Admin", discord.Colour.dark_green(), ["manage_messages"]),
    ("🌟 Head Mod", discord.Colour.purple(), ["kick_members", "ban_members", "manage_messages"]),
    ("⭐ Mod", discord.Colour.magenta(), ["kick_members", "manage_messages"]),
    ("💎 Middleman", discord.Colour.dark_blue(), ["manage_messages"]),
    ("✅ Verified Trader", discord.Colour.green(), []),
    ("⛔ Scammer", discord.Colour.red(), []),
    ("👤 Member", discord.Colour.light_grey(), [])
]

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.command()
async def build(ctx):
    guild = ctx.guild
    await ctx.send("⚒️ Rebuilding server... this may take a moment!")

    # 1. Delete all channels
    for channel in guild.channels:
        await channel.delete()

    # 2. Delete all roles (skip @everyone)
    for role in guild.roles:
        if role.name != "@everyone":
            try:
                await role.delete()
            except:
                pass

    # 3. Create roles with permissions
    role_objects = {}
    for role_name, colour, perms in roles_data:
        permissions = discord.Permissions()
        for perm in perms:
            setattr(permissions, perm, True)

        role_objects[role_name] = await guild.create_role(
            name=role_name,
            colour=colour,
            permissions=permissions
        )

    # 4. Rebuild categories and channels
    for category_name, channels in server_structure.items():
        category = await guild.create_category(category_name)
        for channel_name in channels:
            await guild.create_text_channel(channel_name, category=category)

    await ctx.send("🎉 Server setup complete with roles and permissions!")

import os
TOKEN = os.getenv("TOKEN")
bot.run(TOKEN)