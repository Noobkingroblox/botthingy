import discord
from discord.ext import commands
from discord import app_commands
from discord import Embed, Color
import json
import datetime
from datetime import date
import os

# Use commands.Bot so you can do both prefix and slash commands
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
GUILD_IDS = [1403354530359414784, 1279736757965033494]  # your guild IDs

@bot.event
async def on_ready():
    for guild_id in GUILD_IDS:
        guild = discord.Object(id=guild_id)
        await bot.tree.sync(guild=guild)
    print("Commands synced to all guilds in GUILD_IDS.")
    
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith(('ure dumb', 'ure bad', 'ure stupid')):
        await message.channel.send('no u')

    if message.content.startswith('yo bot send rule rq i dont wanna code this'):
        if not message.author.id == 531038723270246410:
            return
        embed = Embed(
            title="📜 ＫΣＮＳΞＩ Ｃｌａｎ░Ｃｏｄｅ░ｏｆ░Ｈｏｎｏｕｒ",
            color=Color.red()
        )
        embed.add_field(
            name="-# Code of Honour #-",
            value=(
                "• **Respect the Clan and Allies** – Speak and act with honour; no insults, dishonourable speech, or cruelty.\n"
                "\n"
                "• **No Dishonourable Noise** – Avoid spam, meaningless chatter, or striking the gong without cause.\n"
                "\n"
                "• **Keep the Halls Pure** – No obscene, lewd, or overly gory content.\n"
                "\n"
                "• **Stay True to Your Path** – Use correct channels; keep topics where they belong.\n"
                "\n"
                "• **No Unauthorised Alliances** – No advertising or sharing secrets without Tenshi KENSEI’s approval.\n"
                "\n"
                "• **Obey the Tenshi KENSEI, Ryujin, Shogun, and Daimyō** – Follow orders without question.\n"
                "\n"
                "• **No False Banners** – Do not impersonate others.\n"
                "\n"
                "• **Bear a Worthy Name** – Username must be respectful and fitting for a warrior.\n"
                "\n"
                "• **Report Dishonour** – Report to the Daimyō instead of starting conflict.\n"
                "\n"
                "• **Uphold the Clan’s Honour** – Act and speak to reflect the clan’s spirit."
            ),
            inline=False
        )

        embed2 = Embed(
            title="⚔️ Punishment System",
            color=Color.dark_red()
        )
        embed2.add_field(
            name="-# Punishment System #-",
            value=(
                "• **First Offense** – Verbal Caution (Reminder of the Code of Honour).\n"
                "\n"
                "• **Second Offense** – Written Scroll of Warning (Recorded in clan archives).\n"
                "\n"
                "• **Third Offense** – Temporary Exile (Banned for a set number of days).\n"
                "\n"
                "• **Fourth Offense** – Long Exile (Unable to speak in the halls).\n"
                "\n"
                "• **Final Offense** – Permanent Banishment (Removed from clan records)."
            ),
            inline=False
        )

        embed.set_footer(text="KENSEI Clan • Honour Above All")
        await message.channel.send(embeds=[embed, embed2])
        
    if message.content.startswith('yo bot send training rq i dont wanna code this'):
     if message.author.id != 531038723270246410:
        return
     embed = Embed(
        title="📘 Trainer's Guide",
        description="Follow this guide to run effective training sessions.",
        color=Color.red()
    )

    # Before Training
     embed.add_field(
        name="📍 Before Training Starts",
        value=(
            "• Set up the training area before trainee joins.\n"
            "• Remove distractions — kick others unless they’re helping.\n"
            "• Use proper grammar and explain at the trainee’s level."
        ),
        inline=False
    )

    # Warm-up
     embed.add_field(
        name="🔥 Warm-up / Starting Evaluation",
        value=(
            "1. Spar 4–5 rounds with the trainee.\n"
            "2. Watch closely for mistakes (movement, defense, attacking).\n"
            "3. Give clear, simple feedback after warm-up."
        ),
        inline=False
    )

   
     embed.add_field(
        name="🎯 Skills to Cover (Trainee's Choice)",
        value=(
            "**Basic Attacks** – Block cancel, fighting rules (never 3rd swing), combos, counters, trades.\n"
            "**Basic Defense** – Blocking, parrying on low stamina.\n"
            "**Positioning/Spacing** – Enemy range, movement, awareness.\n"
            "**Techniques/Mind Games** – Baiting, reading enemy style.\n"
            "**Awareness/Adaptability** – Reading opponents, reaction.\n"
            "**Block Bypass** – 2-hit method, maybe 1-hit."
        ),
        inline=False
    )

    # Testing
     embed.add_field(
        name="🧪 Stage Testing",
        value=(
            "• After each stage, test the trainee.\n"
            "• If they fail, repeat until they understand.\n"
            "• If they understand but can’t explain, it’s fine."
        ),
        inline=False
    )

  
     embed.add_field(
        name="🏆 Post-Training / Final Evaluation",
        value=(
            "• Spar again to test new skills.\n"
            "• Give honest feedback.\n"
            "• Optional: Public server 10–15ks challenge (3 tries).\n"
            "• Rank up only if performance is strong."
        ),
        inline=False
    )

    # Recording
     embed.add_field(
        name="📝 Recording Results",
        value=(
            "• Take a screenshot with trainee.\n"
            "• Write summary: what was taught, strengths, improvements.\n"
            "• Close trainee’s ticket when done."
        ),
        inline=False
    )

    # Reminder
     embed.add_field(
        name="⚠️ Reminder",
        value=(
            "• Always explain clearly.\n"
            "• Keep both trainer and trainee focused.\n"
            "• Don’t rush — the goal is improvement."
        ),
        inline=False
    )

     await message.channel.send(embed=embed)

    if message.content.startswith('yo bot send 1-1 training rq i dont wanna code this'):
        if message.author.id != 531038723270246410:
            return

        embed = Embed(
            title="🎯 Training Options",
            description="When your ticket is created, state **1 or 2** of the following options you want to learn:",
            color=Color.green()
     )

        embed.add_field(
        name="⚔️ Option 1",
        value="Attack / Combos / Block Bypass",
        inline=False
    )

        embed.add_field(
        name="🛡️ Option 2",
        value="Defense / Positioning / Spacing",
        inline=False
    )

        embed.add_field(
        name="👁️ Option 3",
        value="Awareness / Adaptability / Mind Games",
        inline=False
    )

        embed.add_field(
        name="🌀 Option 4",
        value="Techniques / Baits",
        inline=False
    )

    await message.channel.send(embed=embed)
    
        
    await bot.process_commands(message)  # so slash/prefix commands still work
# Slash command


file_path = "data.txt"

try:
    # Read existing data (if file is empty or invalid, start fresh)
    with open(file_path, "r") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            data = {}
except FileNotFoundError:
    print("File not found, creating a new one.")
    data = {}


# Now let's add/update your "table" entries:



# Save the updated data back to the file
with open(file_path, "w") as file:
    json.dump(data, file, indent=4)

print("Data saved successfully!")
admin_list = set()
leaderadmin = [531038723270246410]

@bot.tree.command(name="hey")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def sayHello(interaction: discord.Interaction, message: str):
    if interaction.user.id not in admin_list:
        return
    await interaction.response.send_message(message)

@bot.tree.command(name="admin_only")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def admin_only(interaction: discord.Interaction, password: str):
    if password == 'IdkWhatToMakeThePassWordSoThisShouldBeSafeRight?' or interaction.user.id in leaderadmin:
        admin_list.add(interaction.user.id)
        await interaction.response.send_message("✅ You are now an Admin!", ephemeral=True)
    else:
        await interaction.response.send_message("❌ Wrong code.", ephemeral=True)

@bot.tree.command(name="shutdown")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def shutdown(interaction: discord.Interaction):
    if interaction.user.id not in admin_list:
        await interaction.response.send_message("❌ You don't have permission.", ephemeral=True)
        return
    await interaction.response.send_message("👋 Shutting down...")
    await bot.close()

import json

@bot.tree.command(name="view_top_player")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def send_quote(interaction: discord.Interaction, path: int):
    # Load data fresh from file
    try:
        with open(file_path, "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    # Path name mapping
    path_names = {
        1: "Hayabusa no Michi (隼の道 – Path of the Falcon)",
        2: "Yari no Michi (槍の道 – Path of the Spear)",
        3: "Kage no Michi (影の道 – Path of Shadows)",
        4: "Oni no Michi (鬼の道 – Path of the Demon)",
        5: "Kensei no Michi (剣聖の道 – Path of the Sword Saint)"
    }

    if path not in path_names:
        await interaction.response.send_message("❌ Invalid path number!", ephemeral=True)
        return

    name = path_names[path]
    message = f"**{name}:**\n{data.get(name, 'No data available for this path.')}"
    await interaction.response.send_message(message)



@bot.tree.command(name="set_top_player")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def set_top_player(interaction: discord.Interaction, path: int, player_name: discord.Member):
    # Permission check (fixed logic so leaderadmin is always allowed)
    if (interaction.user.id not in admin_list) and (interaction.user.id not in leaderadmin):
        await interaction.response.send_message("❌ You don't have permission.", ephemeral=True)
        return

    # Load current data
    try:
        with open(file_path, "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    # Define path names (keep in sync with your other commands)
    path_names = {
        1: "Hayabusa no Michi (隼の道 – Path of the Falcon)",
        2: "Yari no Michi (槍の道 – Path of the Spear)",
        3: "Kage no Michi (影の道 – Path of Shadows)",
        4: "Oni no Michi (鬼の道 – Path of the Demon)",
        5: "Kensei no Michi (剣聖の道 – Path of the Sword Saint)"
    }

    if path not in path_names:
        await interaction.response.send_message("❌ Invalid path number!", ephemeral=True)
        return

    # Update data
    path_key = path_names[path]
    data[path_key] = player_name

    # Save data back
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

    # Confirm
    await interaction.response.send_message(f"✅ Top player for **{path_key}** is changed to **{player_name}**! At {date.today()}")

@bot.tree.command(name="kick")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def kick_user(interaction: discord.Interaction, member: discord.Member, reason: str = "No reason provided"):
    # Permission check
    if (interaction.user.id not in admin_list) and (interaction.user.id not in leaderadmin):
        await interaction.response.send_message("❌ You don't have permission.", ephemeral=True)
        return

    try:
        await member.kick(reason=reason)
        await interaction.response.send_message(f"Cut {member.mention} down, solider - {reason}")
    except Exception as e:
        await interaction.response.send_message(f"❌ Failed to kick: {e}", ephemeral=True)

@bot.tree.command(name="status_set")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def levelset(interaction: discord.Interaction, member: discord.Member, honour: int, demon_soul: int):
    # Load existing data or create empty dict
    if (interaction.user.id not in admin_list) and (interaction.user.id not in leaderadmin):
        await interaction.response.send_message("❌ You don't have permission.", ephemeral=True)
        return
    filename = 'playerdata.json'
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = {}
    else:
        data = {}

    # Update player's data
    data[str(member.id)] = {
        "honour": honour,
        "demon_soul": demon_soul
    }

    # Save updated data back to file
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

    await interaction.response.send_message(f"Updated data for **{str(member.id)}**:\nHonour = {honour}, Demon Soul = {demon_soul}", ephemeral=True)

@bot.tree.command(name="status_give")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def status_give(interaction: discord.Interaction, member: discord.Member, honour: int, demon_soul: int):
    # Permission check
    if (interaction.user.id not in admin_list) and (interaction.user.id not in leaderadmin):
        await interaction.response.send_message("❌ You don't have permission.", ephemeral=True)
        return

    filename = 'playerdata.json'
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = {}
    else:
        data = {}

    user_key = str(member.id)

    # Get current stats or start at zero
    current_honour = data.get(user_key, {}).get("honour", 0)
    current_demon_soul = data.get(user_key, {}).get("demon_soul", 0)

    # Add the new amounts
    new_honour = current_honour + honour
    new_demon_soul = current_demon_soul + demon_soul

    # Update the data
    data[user_key] = {
        "honour": new_honour,
        "demon_soul": new_demon_soul
    }

    # Save back to file
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

    await interaction.response.send_message(
        f"Added to **{member.display_name}**:\n"
        f"Honour: {current_honour} + {honour} = {new_honour}\n"
        f"Demon Soul: {current_demon_soul} + {demon_soul} = {new_demon_soul}"
 
    )

@bot.tree.command(name="status_view")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def status_view(interaction: discord.Interaction):
    filename = 'playerdata.json'
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = {}
    else:
        data = {}

    user_id_str = str(interaction.user.id)  # Use user ID as key (recommended)
    if user_id_str in data:
        user_data = data[user_id_str]
        honour = user_data.get("honour", "N/A")
        demon_soul = user_data.get("demon_soul", "N/A")

        embed = discord.Embed(
            title=f"Status for {interaction.user.display_name}",
            color=discord.Color.red()
        )
        embed.add_field(name="Honour", value=str(honour), inline=True)
        embed.add_field(name="Demon Soul", value=str(demon_soul), inline=True)
        embed.set_footer(text="Your player stats")

        await interaction.response.send_message(embed=embed, ephemeral=True)
    else:
        await interaction.response.send_message("❌ Data not found for you.", ephemeral=True)


@bot.tree.command(name="status_flex")
@app_commands.guilds(*[discord.Object(id=g) for g in GUILD_IDS])
async def status_view(interaction: discord.Interaction):
    filename = 'playerdata.json'
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = {}
    else:
        data = {}

    user_id_str = str(interaction.user.id)  # Use user ID as key (recommended)
    if user_id_str in data:
        user_data = data[user_id_str]
        honour = user_data.get("honour", "N/A")
        demon_soul = user_data.get("demon_soul", "N/A")

        embed = discord.Embed(
            title=f"Status for {interaction.user.display_name}",
            color=discord.Color.red()
        )
        embed.add_field(name="Honour", value=str(honour), inline=True)
        embed.add_field(name="Demon Soul", value=str(demon_soul), inline=True)
        embed.set_footer(text="Your player stats")

        await interaction.response.send_message(embed=embed)
    else:
        await interaction.response.send_message("❌ Data not found for you.", ephemeral=True)

bot.run('MTQwMzcyMzczMTAyNDc0NDQ0OQ.GfBs6V.W95ZCXGkDSBHHr9sTAvGaMRy7Mfb6aSeobYa2A')