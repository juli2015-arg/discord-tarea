import discord
from discord.ext import commands
import requests
import random

# -------- CONFIGURACIÓN --------
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='?', intents=intents, help_command=None)

# -------- EVENTOS --------
@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')
    print('------')

# -------- COMANDOS BÁSICOS --------
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh: int = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def add(ctx, left: int, right: int):
    await ctx.send(left + right)

@bot.command()
async def sumar(ctx, num1: int, num2: int):
    resultado = num1 + num2
    await ctx.send(f'El resultado de {num1} + {num2} es {resultado}')

# -------- COMANDOS RANDOM --------
@bot.command()
async def roll(ctx, dice: str):
    try:
        rolls, limit = map(int, dice.split('d'))
    except:
        await ctx.send('Formato correcto: NdN (ej: 2d6)')
        return

    result = ', '.join(str(random.randint(1, limit)) for _ in range(rolls))
    await ctx.send(result)

@bot.command()
async def choose(ctx, *choices: str):
    await ctx.send(random.choice(choices))

@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    for _ in range(times):
        await ctx.send(content)

# -------- INFO USUARIO --------
@bot.command()
async def joined(ctx, member: discord.Member):
    await ctx.send(f'{member.name} se unió {discord.utils.format_dt(member.joined_at)}')

# -------- COMANDO COOL --------
@bot.group()
async def cool(ctx):
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} no es cool')

@cool.command(name='bot')
async def cool_bot(ctx):
    await ctx.send('Sí, el bot es cool 😎')

# -------- API PATO 🦆 --------
def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command()
async def duck(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

# -------- MANUALIDADES --------
@bot.command()
async def manualidades(ctx):
    ideas = [
        "Macetas y jardines verticales",
        "Comederos para pájaros",
        "Lámparas y luminarias",
        "Organizadores de escritorio",
        "Terrarios",
        "Flores decorativas",
        "Llaveros y accesorios",
        "Porta lápices",
        "Bolsos y carteras",
        "Figuras de animales"
    ]

    mensaje = "\n".join(f"{i+1}. {item}" for i, item in enumerate(ideas))
    await ctx.send(mensaje)

# -------- GENERADOR DE CONTRASEÑAS --------
def gen_pass(length):
    chars = "+-/*!&$#?=@<>"
    return ''.join(random.choice(chars) for _ in range(length))

@bot.command()
async def contraseña(ctx):
    await ctx.send(gen_pass(8))

# -------- JUEGO CARA O CRUZ --------
@bot.command()
async def jugar(ctx):
    await ctx.send("Elegí: cara o cruz")

@bot.command()
async def elegir(ctx, eleccion: str):
    eleccion = eleccion.lower()

    if eleccion not in ["cara", "cruz"]:
        await ctx.send("Tenés que elegir 'cara' o 'cruz'")
        return

    resultado = random.choice(["cara", "cruz"])
    await ctx.send(f"Salió: {resultado}")

    if eleccion == resultado:
        await ctx.send("¡Ganaste! 🎉")
    else:
        await ctx.send("Perdiste 😢")

# -------- EMOJIS --------
@bot.command()
async def enojado(ctx):
    await ctx.send("😡")

@bot.command()
async def pro(ctx):
    await ctx.send("😎")

@bot.command()
async def perro(ctx):
    await ctx.send("🐶")

@bot.command()
async def gato(ctx):
    await ctx.send("🐱")

@bot.command()
async def help(ctx):
    lista = []

    for command in bot.commands:
        lista.append(f"?{command.name}")

    mensaje = "📜 **Lista de comandos:**\n\n" + "\n".join(lista)

    await ctx.send(mensaje)

@bot.command()
async def help2(ctx):
    mensaje = """
📜 **Lista de comandos:**

👋 **Básicos**
?hello → Saluda
?heh [número] → Repite "he"
?add num1 num2 → Suma números
?sumar num1 num2 → Suma números

🎲 **Random / Juegos**
?roll NdN → Tirar dados (ej: 2d6)
?choose opción1 opción2 → Elegir al azar
?jugar → Inicia cara o cruz
?elegir cara/cruz → Jugar

🖼️ **Imágenes**
?meme → Envía un meme(No funcina)
?animales → Imagen de animal(No funciona)
?duck → Imagen de pato 🦆

📊 **Otros**
?joined @usuario → Fecha de ingreso
?manualidades → Ideas recicladas
?contraseña → Genera contraseña

😎 **Emojis**
?enojado → 😡
?pro → 😎
?perro → 🐶
?gato → 🐱
"""
    await ctx.send(mensaje)

@bot.event
async def on_member_join(member):
    canal = member.guild.system_channel  # canal por defecto del servidor

    if canal is not None:
        await canal.send(
            f"👋 Bienvenido {member.mention}!\n"
            "Si necesitas ayuda escribe **?help** en el chat y te dirá todos los comandos 🤖"
        )

# -------- EJECUTAR BOT --------
bot.run('')
