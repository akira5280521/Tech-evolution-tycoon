from PIL import Image,ImageDraw
order=[l.strip() for l in open('data/order.txt') if l.strip()]
for s in range(0,len(order),6):
    W=Image.new('RGB',(3*820,2*840),(40,40,44)); d=ImageDraw.Draw(W)
    for i,k in enumerate(order[s:s+6]):
        im=Image.open(f'../icons_v5/{k}_v5sotn.png').crop((14,14,114,114)).resize((800,800),Image.NEAREST)
        x=(i%3)*820+10; y=(i//3)*840+10; W.paste(im,(x,y)); d.text((x,y+804),f"{s+i+1} {k} (8x, crop 14-114)",fill=(255,230,120))
    W.save(f'../proofs/check8x/check8x_{s//6+1:02d}.png')
