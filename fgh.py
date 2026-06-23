import discord
from discord.ext import commands
import pyttsx3

import requests
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='.', intents=intents)



engine = pyttsx3.init()
intents = discord.Intents.default()
intents.message_content = True


@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')


# wttr.in üzerinden hava durumu alma
def get_weather(city: str) -> str:
    base_url = f"https://wttr.in/{city}?format=%C+%t"
    response = requests.get(base_url)

    if response.status_code == 200:
        return response.text.strip()
    else:
        return """Hava durumu verileri alınamadı.
                Lütfen daha sonra tekrar deneyin."""


def speak(text: str):
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()

# !weather komutu işleyici


@bot.command()
async def weather(ctx, *, city: str):
    weather_info = get_weather(city)
    await ctx.send(f"{city} için hava durumu: {weather_info}")
    speak(weather_info)


@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')


@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh) 


@bot.command()
async def naberkanka(ctx):
    await ctx.send('iyidir')


@bot.command()
async def mem1(ctx):
    with open('images/mem 1.png', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
        # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)


@bot.command()
async def mem2(ctx):
    with open('images/mem 2.png', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
        # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)


@bot.command()
async def mem3(ctx):
    with open('images/mem 3.png', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
        # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)


@bot.command()
async def nasılsın(ctx):
    await ctx.send('çok iyiyim')


@bot.command()
async def banaemojiatarmısın(ctx):
    await ctx.send('😄')


@bot.command()
async def görüşürüz(ctx):
    await ctx.send('baybay aga ❤️🩷🧡💚💛💙🩵 ')


@bot.command()
async def banakomikemojiatarmısın(ctx):
    await ctx.send('ellbette 🤑 ')


@bot.command()
async def spekdoyuenglis(ctx):
    await ctx.send('yes I dou englis ')


@bot.command()
async def howoldareyou(ctx):
    await ctx.send("""I dont have an age like a person does.
                   I am a large language model, developed.😊""")


@bot.command()
async def whatisyourname(ctx):
    await ctx.send("my name is tur86")


@bot.command()
async def howareyou(ctx):
    await ctx.send("I fine tenx")


@bot.command()
async def goodbye(ctx):
    await ctx.send("bye💚💛💙🩵😊")


@bot.command()
async def acıktınmı(ctx):
    await ctx.send("evet")


@bot.command()
async def süperligindevleri(ctx):
    await ctx.send("""süperligin en devleri sırasıyla şöyledir
                   Galatasaray
                    Fenerbahçe
                    Trabzonspor
                    Beşiktaşdır""")


@bot.command()
async def senhangitakımlısın(ctx):
    await ctx.send('trabzonsporluyum ')


@bot.command()
async def dünyanıneniyikaleciisi(ctx):
    await ctx.send(""" Günümüzde birçok futbol otoritesi, Alisson Becker,
                   Thibaut Courtois ve Gianluigi Donnarumma gibi isimleri
                    en üst seviyede görür.
                    Tarihin en büyük kalecileri arasında ise Lev Yashin
                    (Ballon d'Or kazanan tek kaleci), Gianluigi Buffon,
                    Manuel Neuer ve Iker Casillas sıkça anılır.""")


@bot.command()
async def dünyanıneniyifutbolcusu(ctx):
    await ctx.send("""Tarihin en iyi futbolcusu soruluyorsa, en yaygın cevap
                        lionel Messi'dir.
                        Bunun başlıca nedenleri:
                        Rekor sayıda 8 Ballon d'Or kazanmıştır.
                        2022'de FIFA World Cup şampiyonluğu yaşamıştır.
                        Birçok futbol otoritesi ve istatistik
                        değerlendirmesinde tüm zamanların
                        en iyisi olarak gösterilmektedir.
                        Elbette Cristiano Ronaldo, Pelé ve Diego Maradona
                        gibi isimleri en büyük futbolcu
                        olarak görenler de vardır.
                        Kısacası:
                        Tüm zamanların en iyisi: Lionel Messi (en yaygın görüş)
                        En büyük rakibi: Cristiano Ronaldo
                        Futbol tarihinin diğer efsaneleri:
                        Pelé ve Diego Maradona.""")


@bot.command()
async def witz(ctx):
    await ctx.send("""Du bist eine total ungeschälte Gurke, ein pummeliges,
                   Fleischklops, Huhn. """)



