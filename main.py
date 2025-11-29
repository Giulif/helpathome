import discord
import random
import os
import requests
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Hai fatto l\'accesso come {bot.user}')

@bot.command()
async def ciao(ctx):
    await ctx.send(f'Ciao! Sono un bot {bot.user}!')


@bot.command()
async def cat(ctx):
    img_name = random.choice(os.listdir('image'))
    with open(f'image/{img_name}', 'rb') as f:
            picture = discord.File(f)
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Una volta chiamato il comando duck, il programma richiama la funzione get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def places(ctx):
    with open(f'image/places.JPG', 'rb') as f:
            picture = discord.File(f)
    await ctx.send(file=picture)

@bot.group()
async def iltuoaiutante(ctx):
    if ctx.invoked_subcommand is None:
        await ctx.send(f'I comandi che puoi scrivere sono: plastica, carta, vetro, cibo, come pulisco la casa?, come mi preparo per il primo giorno di scuola media?')


@iltuoaiutante.command(name='plastica')
async def _bot(ctx):
    await ctx.send('La plastica bisogna come le bottigliette, o i sacchetti delle merendine bisogna buttarle nel cestino blu se sei a scuola o nel sacchetto azzurro se sei a casa')

@iltuoaiutante.command(name='carta')
async def _bot(ctx):
    await ctx.send('La carta come i fogli usati per scrivere e disegnare vanno buttati nel cestino giallo')

@iltuoaiutante.command(name='vetro')
async def _bot(ctx):
    await ctx.send('Il vetro lo devi buttare con attenzione con le lattine nel cestino blu quando sei a casa')

@iltuoaiutante.command(name='cibo')
async def _bot(ctx):
    await ctx.send("Il cibo va buttato nel cestino marrone nel quale c'è scritto umido")

@iltuoaiutante.command(name='comepuliscolacasa?')
async def _bot(ctx):
    await ctx.send("Per pulire la casa prima di tutto chiedi ai tuoi genitori dove si trovano gli oggetti per pulire, poi passa l'aspirapolvere, lava per terra e metti in ordine la tua stanza, dopo che hai finito tutto chiedi ai tuoi genitori se gli serve una mano a fare altro e poi se hanno bisogno ascolta quello che ti dicono e aiutali; molto probabilmente se li aiuti la prossima volta che gli chiedera qualcosa ti diranno di si")

@iltuoaiutante.command(name='comemipreparoperilprimogiornodiscuolamedia?')
async def _bot(ctx):
    await ctx.send('Inizia comprando tutto il materiale: una penna blu o nera e una rossa, degli evidenziatori, il diario, almeno un paio di quaderni perchè poi i professori ti diranno come li vogliono, tutti i libri delle materie che farai, stai tranquillo e divertiti, cerca di fare amicizia perchè con i tuoi compagni dovrai passare 3 anni')
