import aiosqlite as asl # pyright: ignore[reportMissingImports]
import os
    #──── ୨୧ ────


    #──── ୨୧ ────
class memory: #создание файла  который содержит все функции для работы с бд
    def __init__(self, memories = 'memories.db'): #запускается один раз во время создания структкры; селф пишется всегда если это класс и указывает на то к какому объекту мы обращаемся (говорит питону с чем именно надо работать. как USE в SQL; cup - название переменной которая хрнаит в себе данные )
        self.memories = memories #привязка для того чтобы путь к бд не стерся сразу 
    #──── ୨୧ ────


    #──── ୨୧ ────
    async def awake(self, stars: tuple):
            if stars:
                pack = ''
                for i in stars:
                    pack += f'{i} '
                return pack.strip()
            else:
                return 'None'
    #──── ୨୧ ────


    #──── ୨୧ ────
    async def touch(self, u, x = None): 
        if x == None:
            x = ()

        async with asl.connect(self.memories) as milk:
            await milk.execute('PRAGMA foreign_keys=ON')
            await milk.execute(u,x)
            await milk.commit() #коммтт и клоуз вызываются именно у ПОДКЛЮЧЕНИЯ  а не у курсора ф!!

    async def see(self, u, x = None):
        async with asl.connect(self.memories) as milk:
            await milk.execute('PRAGMA foreign_keys=ON')
            if x == None:
                x = ()       
            oi = await milk.execute(u, x)
            cost = await oi.fetchall() 
            return(cost)
