import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def plastico(ctx):
    await ctx.send('mano,o plastico é um material que demora mais de 400 anos para se decompor, e quando se decompõe, libera substâncias tóxicas que podem contaminar o solo e a água. Além disso, o plástico é um dos principais responsáveis pela poluição dos oceanos, onde milhões de animais marinhos morrem a cada ano por ingestão ou enredamento em resíduos plásticos. Portanto, é importante reduzir o consumo de plástico e buscar alternativas mais sustentáveis para proteger o meio ambiente.entao vey recicla o plastico e ajuda a proteger o meio ambiente.')

@bot.command()
async def papel(ctx):
    await ctx.send('mano,O papel é um material biodegradável, o que significa que ele pode se decompor naturalmente no meio ambiente. No entanto, a produção de papel pode ter um impacto significativo no meio ambiente, especialmente se for feita a partir de árvores nativas e sem práticas sustentáveis. A produção de papel pode levar ao desmatamento, à perda de habitat para animais e à emissão de gases de efeito estufa. Além disso, o papel pode ser reciclado para reduzir a necessidade de produção de papel novo e minimizar o impacto ambiental. Portanto, é importante usar o papel com moderação e reciclar sempre que possível para ajudar a proteger o meio ambiente. entao vey recicla o papel e ajuda a proteger o meio ambiente.')

@bot.command()
async def vidro(ctx):
    await ctx.send('mano,O vidro é um material reciclável e reutilizável, o que o torna uma opção mais sustentável em comparação com outros materiais, como o plástico. O vidro pode ser reciclado infinitamente sem perder sua qualidade, o que significa que ele pode ser transformado em novos produtos de vidro sem a necessidade de extrair mais recursos naturais. Além disso, o vidro é um material durável e resistente, o que o torna uma opção popular para embalagens de alimentos e bebidas. No entanto, a produção de vidro pode ter um impacto ambiental significativo, especialmente se for feita a partir de matérias-primas não renováveis ou se envolver processos de fabricação intensivos em energia. Portanto, é importante reciclar o vidro sempre que possível e buscar alternativas mais sustentáveis para reduzir o impacto ambiental. Entao vey recicla o vidro e ajuda a proteger o meio ambiente.')

@bot.command()
async def resumo(ctx):
    await ctx.send('mano,reciclar é o processo de transformar materiais usados em novos produtos para evitar o desperdício e reduzir a quantidade de resíduos que vão para os aterros sanitários. A reciclagem ajuda a conservar recursos naturais, economizar energia e reduzir a poluição. Materiais como plástico, papel, vidro e metal podem ser reciclados, e é importante separar esses materiais corretamente para garantir que sejam reciclados de forma eficaz. Reciclar é uma maneira simples e eficaz de ajudar a proteger o meio ambiente e promover a sustentabilidade. entao vey recicla e ajuda a proteger o meio ambiente.')
bot.run("token")
