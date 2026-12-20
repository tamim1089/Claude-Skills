import asyncio,edge_tts
Q='بكم الأناناس؟ وهل يمكنني تذوقه أولاً؟'
async def g(v,n,t,r='+0%',p='+0Hz'):
    try: await edge_tts.Communicate(t,v,rate=r,pitch=p).save(f'ar/{n}.mp3'); print(n,'ok')
    except Exception as e: print(n,str(e)[:100])
async def main(): await asyncio.gather(g('ar-AE-HamdanNeural','hq',Q),g('ar-AE-FatimaNeural','fq',Q),g('ar-AE-FatimaNeural','fw','طعم حلو!'),g('ar-AE-HamdanNeural','ha','أناناس!'),g('ar-AE-FatimaNeural','fa','أناناس!'))
asyncio.run(main())
