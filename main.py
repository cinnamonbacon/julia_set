from PIL import Image

width = 1000
height = 1000
scale = 300
iterations = 1000
colour_scale = 10

img = Image.new(mode = 'RGB',size = (width,height))
pixel_map = img.load()

print("Re(c)=")
re_c = float(input())
print("Im(c)=")
im_c = float(input())
c = complex (re_c,im_c)

def pixel_to_complex(x, y):
    return complex((x-width/2)/scale,-(y-height/2)/scale)

for x in range(width):
    for y in range(height):
        z = pixel_to_complex(x,y)
        pixel_map[x,y] = (255,255,255)
        for i in range(iterations):
            if abs(z) > abs(c)+1:
                colour = int((i/colour_scale) * 255)
                pixel_map[x,y] = (0,0,colour)
                break;
            z = z**2+c

        
img.save("images/julia_"+ str(c)+".png", format="png")
