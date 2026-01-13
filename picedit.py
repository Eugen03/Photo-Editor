import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg


def change_brightness(image, value):
    image = image.copy()
    
    for row in range(len(image)):
        for col in range(len(image[0])):
            for i in range (3):
                if 0 <= (image[row][col][i] + value) <= 255:
                    image[row][col][i] += value
                elif (image[row][col][i] + value) > 255:
                    image[row][col][i] = 255
                else:
                    image[row][col][i] = 0
                
    return image 
  
def change_contrast(image, value):
    image = image.copy()
    F = (259 * (value + 255)) / (255 * (259 - value))
    for row in range(len(image)):
        for col in range(len(image[0])):
            for i in range (3):
                rgb = image[row][col][i]
                new_rgb = ((F * (rgb - 128)) + 128)
                
                if new_rgb > 255:
                    image[row][col][i] = 255
                elif new_rgb < 0:
                    image[row][col][i] = 0
                else:
                    image[row][col][i] = new_rgb
                
    return image 

def grayscale(image):
    image = image.copy()
    for row in range(len(image)):
        for col in range(len(image[0])):
            R = image[row][col][0]
            G = image[row][col][1]
            B = image[row][col][2]
            for i in range (3):
                image[row][col][i] = ((0.3*R)+(0.59*G)+(0.11*B))
                
    return image

def blur_effect(image):
    img = image.copy()
    K = [[0.0625, 0.125, 0.0625], [0.125, 0.25, 0.125], [0.0625, 0.125, 0.0625]]
    K = np.array(K)
    
    #Iterate through image
    for row in range(1, len(img) - 1):
        for col in range(1, len(img[0]) - 1):
            
            #For each RGB
            for i in range (3):
                M = image[row-1:row+2, col-1:col+2, i]
                img[row][col][i] = np.sum(M*K)
                
                if img[row][col][i] > 255:
                    img[row][col][i] = 255
                    
                elif img[row][col][i] < 0:
                    img[row][col][i] = 0
        

    return img

def edge_detection(image):
    img = image.copy()
    K = [[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]]
    K = np.array(K)
    
    #Iterate through image
    for row in range(1, len(img) - 1):
        for col in range(1, len(img[0]) - 1):
            
            #For each RGB
            for i in range (3):
                M = image[row-1:row+2, col-1:col+2, i]
                img[row][col][i] = np.sum(M*K)
                
                img[row][col][i] += 128
                
                if img[row][col][i] > 255:
                    img[row][col][i] = 255
                    
                elif img[row][col][i] < 0:
                    img[row][col][i] = 0

    return img

def embossed(image):
    img = image.copy()
    K = [[-1, -1, 0], [-1, 0, 1], [0, 1, 1]]
    K = np.array(K)
    
    #Iterate through image
    for row in range(1, len(img) - 1):
        for col in range(1, len(img[0]) - 1):
            
            #For each RGB
            for i in range (3):
                M = image[row-1:row+2, col-1:col+2, i]
                img[row][col][i] = np.sum(M*K)
                
                img[row][col][i] += 128
                
                if img[row][col][i] > 255:
                    img[row][col][i] = 255
                    
                elif img[row][col][i] < 0:
                    img[row][col][i] = 0
    
    return img

def rectangle_select(image, x, y):
    select_mask = np.zeros([len(image), len(image[0])])

    for i in range(x[0], y[0]+1):
        for j in range(x[1], y[1]+1):
            select_mask[i, j] = 1
            
    return select_mask

def magic_wand_select(image, x, thres):                
    rows, cols, _ = image.shape
    
    mask = np.zeros((rows, cols), dtype=int)
    
    start_color = image[x[0], x[1]]
    
   
    stack = [x]
    
    while stack:
        
        current = stack.pop()
        r, c = current
        
       
        if mask[r, c] == 1:
            continue
        
       
        current_color = image[r, c]
        r_avg = (start_color[0] + current_color[0]) / 2
        delta_r = start_color[0] - current_color[0]
        delta_g = start_color[1] - current_color[1]
        delta_b = start_color[2] - current_color[2]
        dist = np.sqrt((2 + r_avg / 256) * delta_r**2 + 4 * delta_g**2 + (2 + (255 - r_avg) / 256) * delta_b**2)
        
        
        if dist <= thres:
            mask[r, c] = 1
            
            if r > 0:
                stack.append((r - 1, c))
            if r < rows - 1:
                stack.append((r + 1, c))
            if c > 0:
                stack.append((r, c - 1))
            if c < cols - 1:
                stack.append((r, c + 1))
    
    return mask

def compute_edge(mask):           
    rsize, csize = len(mask), len(mask[0]) 
    edge = np.zeros((rsize,csize))
    if np.all((mask == 1)): return edge        
    for r in range(rsize):
        for c in range(csize):
            if mask[r][c]!=0:
                if r==0 or c==0 or r==len(mask)-1 or c==len(mask[0])-1:
                    edge[r][c]=1
                    continue
                
                is_edge = False                
                for var in [(-1,0),(0,-1),(0,1),(1,0)]:
                    r_temp = r+var[0]
                    c_temp = c+var[1]
                    if 0<=r_temp<rsize and 0<=c_temp<csize:
                        if mask[r_temp][c_temp] == 0:
                            is_edge = True
                            break
    
                if is_edge == True:
                    edge[r][c]=1
            
    return edge

def save_image(filename, image):
    img = image.astype(np.uint8)
    mpimg.imsave(filename,img)

def load_image(filename):
    img = mpimg.imread(filename)
    if len(img[0][0])==4:
        img = np.delete(img, 3, 2)
    if type(img[0][0][0])==np.float32:  
        img = img*255
        img = img.astype(np.uint8)
    mask = np.ones((len(img),len(img[0]))) 
    img = img.astype(np.int32)
    return img, mask

def display_image(image, mask):
    tmp_img = image.copy()
    edge = compute_edge(mask)
    for r in range(len(image)):
        for c in range(len(image[0])):
            if edge[r][c] == 1:
                tmp_img[r][c][0]=255
                tmp_img[r][c][1]=0
                tmp_img[r][c][2]=0
 
    plt.imshow(tmp_img)
    plt.axis('off')
    plt.show()
    print("Image size is",str(len(image)),"x",str(len(image[0])))



def apply_filter(img, new_img, mask):
    image = img.copy()
    for r in range(len(image)):
        for c in range(len(image[0])):
            if mask[r][c] == 1:
                image[r][c] = new_img[r][c]
    return image
                



def menu():
    
    img = mask = np.array([])  
    
    while True:
        user_input = input("What do you want to do? \ne - exit \nl - load an image \ns - save the current picture \n1 - adjust brightness \n2 - adjust contrast \n3 - apply grayscale \n4 - apply blur \n5 - edge detection \n6 - embossed \n7 - rectangle select \n8 - magic wand select \n")
        if user_input == 'e':
            return 0
        elif user_input == 'l':
            while True:
                try:
                    filename = input("Enter the name of image file: ")
                    img, mask = load_image(filename)
                    #print(img)
                    display_image(img, mask)
                    if len(img) != 0:
                        #img = img.copy()
                        break
                    
                except:
                    print("Enter a valid file name!\n")
        
        elif user_input == 's':
            save_name = input("Enter name of file to save as: ") + ".jpg"
            save_image(save_name, img)
        
        elif user_input == '1':
            if len(img) == 0:
                print("Image has not been loaded!")
                continue
            brightness_value = int(input("What is the amount to change the brightness by? "))
            new_img = change_brightness(img, brightness_value)
            image = apply_filter(img, new_img, mask)
            display_image(image, mask)
        
        elif user_input == '2':
            while True:
                factor = int(input("Enter factor value for contrast correction. Must be between -255 and 255 inclusive. "))
                if -255 <= factor <= 255:
                    break
            new_img = change_contrast(img, factor)
            image = apply_filter(img, new_img, mask)
            display_image(image, mask)
            
        elif user_input == '3':
            new_img = grayscale(img)
            image = apply_filter(img, new_img, mask)
            display_image(image, mask)
        
        elif user_input == '4':
            new_img = blur_effect(img)
            image = apply_filter(img, new_img, mask)
            display_image(image, mask)
        
        elif user_input == '5':
            new_img = edge_detection(img)
            image = apply_filter(img, new_img, mask)
            display_image(image, mask)
        
        elif user_input == '6':
            new_img = embossed(img)
            image = apply_filter(img, new_img, mask)
            display_image(image, mask)
        
        elif user_input == '7':
            while True:
                try:
                    x = tuple(map(int, input("Enter the top left pixel position (row, col): ").split(',')))
                    if len(x) != 2:
                        raise ValueError("Please enter exactly two integers for the pixel position.")
                    rows, cols, _ = img.shape
                    if not (0 <= x[0] < rows and 0 <= x[1] < cols):
                        raise ValueError(f"Pixel position out of range. Please enter values within (0, 0) and ({rows-1}, {cols-1}).")
            
                    y = tuple(map(int, input("Enter the pixel position (row, col): ").split(',')))
                    if len(y) != 2:
                        raise ValueError("Please enter exactly two integers for the pixel position.")
                    rows, cols, _ = img.shape
                    if not (0 <= y[0] < rows and 0 <= y[1] < cols) and (y[0] > x[0] and y[1] > x[1]):
                        raise ValueError(f"Pixel position out of range. Please enter values within (0, 0) and ({rows-1}, {cols-1}).")
                        
                    break
                
                except ValueError as ve:
                    print(f"Invalid input: {ve}")
                except Exception as e:
                    print(f"An error occurred: {e}")
                        
            mask = rectangle_select(img, x, y)
            display_image(img, mask)
        
        elif user_input == '8':
            if len(img) == 0:
                print("Image has not been loaded!")
                continue
            while True:
                try:
                    x = tuple(map(int, input("Enter the pixel position (row, col): ").split(',')))
                    if len(x) != 2:
                        raise ValueError("Please enter exactly two integers for the pixel position.")
                    rows, cols, _ = img.shape
                    if not (0 <= x[0] < rows and 0 <= x[1] < cols):
                        raise ValueError(f"Pixel position out of range. Please enter values within (0, 0) and ({rows-1}, {cols-1}).")
                    thres = int(input("Enter the threshold value: "))
                    if thres < 0:
                        raise ValueError("Threshold value must be non-negative.")
                    mask = magic_wand_select(img, x, thres)
                    display_image(img, mask)
                    break
                except ValueError as ve:
                    print(f"Invalid input: {ve}")
                except Exception as e:
                    print(f"An error occurred: {e}")
    
    

       
if __name__ == "__main__":
    menu()






