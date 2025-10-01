import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv 
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='*',intents=intents)

role1 = "steve role"
role2 = "doug role"

@bot.event
async def on_ready():
    print(f"ready, boss.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if "shit" in message.content.lower():
        await message.channel.send(f":thumbsup:")

    if "doug" in message.content.lower():
        await message.channel.send("<:DOUG:1423061658867077221>")

    await bot.process_commands(message)

# *hello
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello, {ctx.author.mention}.")

@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=role1)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assigned to {role1}")
    else:
        await ctx.send(f"no role RIP")

@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name=role1)
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f"{ctx.author.mention} is now removed from {role1}")
    else:
        await ctx.send(f"no role RIP")

@bot.command()
async def dm(ctx, *, msg):
    await ctx.author.send(f"{msg}")

@bot.command()
async def reply(ctx):
    await ctx.reply("I'm just a bot, dude")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)