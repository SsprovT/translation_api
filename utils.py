import asyncio
from googletrans import Translator

async def translate(text):
    async with Translator() as translator:
        translation = await translator.translate(
            text,
            dest='ne'
        )
    return translation.text

