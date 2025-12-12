import nextcord
from nextcord.ext import commands
import requests
import os

# Load secrets from Render Environment Variables
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
CR_API_KEY = os.getenv("CR_API_KEY")

intents = nextcord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Simple ping test
@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

# Clash Royale stat test
@bot.command()
async def crstats(ctx, player_tag: str):
    url = f"https://api.clashroyale.com/v1/players/%23{player_tag.replace('#','')}"
    headers = {"Authorization": f"Bearer {CR_API_KEY}"}

    r = requests.get(url, headers=headers)

    if r.status_code != 200:
        return await ctx.send("Error pulling stats. Check tag or API key.")

    data = r.json()

    trophies = data.get("trophies")
    name = data.get("name")
    level = data.get("expLevel")

    await ctx.send(f"**{name}** — Level {level}\n🏆 Trophies: {trophies}")

bot.run(DISCORD_TOKEN)
