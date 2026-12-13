from PIL import Image,ImageDraw
order=[l.strip() for l in open('data/order.txt') if l.strip()]
W=Image.new('RGB',(12*68,((len(order)+11)//12)*76),(30,30,36)); d=ImageDraw.Draw(W)
for i,k in enumerate(order):
    im=Image.open(f'../icons_v5/{k}_v5sotn.png').resize((64,64),Image.NEAREST); x=(i%12)*68; y=(i//12)*76
    W.paste(im,(x+2,y+2)); d.text((x+2,y+66),f"{i+1}",fill=(200,200,120))
W.save('../proofs/'+(__import__('sys').argv[1] if len(__import__('sys').argv)>1 else 'overview_motherboards_v5_64px.png')+'')
