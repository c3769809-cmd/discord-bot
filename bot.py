import discord
from discord import app_commands
from discord.ext import commands

import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Бот запущен: {bot.user}")


@bot.tree.command(name="xp")
@app_commands.describe(
    action="give, take или info",
    user="Пользователь",
    amount="Количество XP"
)
async def xp(
    interaction: discord.Interaction,
    action: str,
    user: discord.Member,
    amount: int = 0
):
    if not interaction.user.guild_permissions.manage_roles:
        await interaction.response.send_message(
            "❌ Недостаточно прав.",
            ephemeral=True
        )
        return

    if action == "give":
        await interaction.response.send_message(
            f"✅ Выдано {amount} XP пользователю {user.mention}"
        )

    elif action == "take":
        await interaction.response.send_message(
            f"✅ Снято {amount} XP с пользователя {user.mention}"
        )

    elif action == "info":
        await interaction.response.send_message(
            f"📊 Информация об XP пользователя {user.mention}"
        )

    else:
        await interaction.response.send_message(
            "❌ Используй: give, take или info"
        )


@bot.tree.command(name="create_roles")
async def create_roles(interaction: discord.Interaction):

    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message(
            "❌ Нужны права администратора.",
            ephemeral=True
        )
        return

    created = 0

    for level in range(1, 101):
        name = f"{level} уровень"

        existing = discord.utils.get(
            interaction.guild.roles,
            name=name
        )

        if existing is None:
            await interaction.guild.create_role(name=name)
            created += 1

    await interaction.response.send_message(
        f"✅ Готово! Создано ролей: {created}"
    )


bot.run(TOKEN)
