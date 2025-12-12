import discord
from discord.ext import commands
import random

# -------------- CONFIG DEL BOT --------------
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='%', intents=intents)

# ---------------- LISTAS DE FRASES ----------------
frases = [
    "Cuida el planeta, weón. Solo tenemos uno.",
    "Apaga la luz cuando no la uses, bro.",
    "Reciclar no te quita tiempo, deja de poner excusas.",
    "El agua no es infinita, no la malgastes.",
    "Camina más, contamina menos.",
    "No tires basura donde te salga del culo, úsala bien.",
    "Planta un árbol… o mínimo no rompas uno.",
    "Reduce, reutiliza y recicla, no es tan difícil.",
    "Compra solo lo que necesitas, no seas consumista.",
    "Apoya proyectos que respeten el medio ambiente.",
    "Si puedes reparar algo, repáralo. No compres otro.",
    "Usa menos plástico, tu planeta te lo agradecerá.",
    "No quemes cosas a lo idiota, contamina un chingo.",
    "Respeta los animales y su espacio.",
    "La tierra no es tu cenicero, cerdo.",
    "Ahorra energía, que no crece en los árboles.",
    "Si ves basura tirada, sé mejor persona y recógela.",
    "Evita productos con envoltorios innecesarios.",
    "Cada acción cuenta, aunque parezca poca cosa.",
    "Cuida donde vives, no seas irresponsable."
]

frases_consecuencias = [
    "La contaminación del aire provoca problemas respiratorios graves.",
    "Los ríos y lagos se llenan de basura, afectando la vida acuática.",
    "La contaminación del suelo reduce la fertilidad y mata plantas.",
    "El cambio climático aumenta los desastres naturales.",
    "La acumulación de plástico mata a millones de animales marinos.",
    "El calentamiento global derrite los glaciares y sube el nivel del mar.",
    "La deforestación destruye hábitats y especies enteras.",
    "La contaminación lumínica afecta la fauna nocturna.",
    "El exceso de CO2 acidifica los océanos, matando corales.",
    "La contaminación acústica altera la vida de animales y humanos.",
    "Los productos químicos tóxicos afectan la salud humana.",
    "La pérdida de biodiversidad debilita los ecosistemas.",
    "La contaminación industrial puede envenenar el agua potable.",
    "Los pesticidas afectan insectos esenciales como las abejas.",
    "La contaminación plástica entra en la cadena alimenticia.",
    "El smog reduce la visibilidad y daña los pulmones.",
    "La sobreexplotación de recursos genera desertificación.",
    "Los incendios forestales contaminan el aire y destruyen hábitats.",
    "El derretimiento de hielo polar altera corrientes oceánicas.",
    "La contaminación global amenaza la supervivencia de muchas especies.",
    "La contaminación de ríos afecta la agricultura y pesca local.",
    "La acidificación de suelos reduce cosechas y alimentos.",
    "El aumento de temperatura provoca sequías más frecuentes.",
    "La contaminación química puede causar mutaciones genéticas.",
    "Los microplásticos llegan a alimentos y agua que consumimos.",
    "El cambio climático altera patrones climáticos normales.",
    "La basura mal gestionada atrae plagas y enfermedades.",
    "La contaminación de arroyos afecta la fauna terrestre.",
    "La quema de combustibles fósiles aumenta gases de efecto invernadero.",
    "La erosión del suelo por contaminación destruye ecosistemas."
]

# ----------------- EVENTO: BOT ENCENDIDO -----------------
@bot.event
async def on_ready():
    print(f"Bot encendido como {bot.user}")

# ----------------- COMANDO: %example -----------------
@bot.command()
async def example(ctx):
    """Manda una frase random de la lista."""
    frase = random.choice(frases)
    await ctx.send(frase)

# ----------------- COMANDO: %consecuencias -----------------
@bot.command()
async def consecuencias(ctx):
    """Manda una frase random sobre las consecuencias de la contaminación."""
    frase = random.choice(frases_consecuencias)
    await ctx.send(frase)

# ----------------- INICIAR BOT -----------------
# antes de iniciar dale al contro + ñ pa abrir la terminal y poner: pip install discord, despues pones: python main.py
bot.run()
