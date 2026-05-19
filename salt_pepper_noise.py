import numpy as np
import cv2

#adicionando o ruido sal e pimenta em uma imagem

def salt_pepper(image,prob):

    #primeiro passo extrair as dimensoes da imagem
    row, col = image.shape

    #Declare o ratio do ruido
    
    s_vs_p = 0.5 #definindo que metade do ruido sera sal e metade sera pimenta
    output = np.copy(image)#vamos traalhar com essa imagem para nao comprometer a original

    #aplique o ruido em cada pixel indivudualmente
    num_salt = np.ceil(prob * img_gs.size * s_vs_p)
    coords = [np.random.randint(0, i-1 , int(num_salt)) 
    for i in img_gs.shape]

    output[tuple(coords)] = 255

    # Apply pepper noise on each pixel individually
    num_pepper = np.ceil(prob * img_gs.size * (1. - s_vs_p))
    coords = [np.random.randint(0, i - 1, int(num_pepper))
            for i in img_gs.shape]

    output[tuple(coords)] = 0

    resize = cv2.resize(output,(300,300))
    cv2.imshow('resultado',resize)
    cv2.waitKey(0)

    return output


img_gs = cv2.imread('rose_gray.png', 0)

#chamar a função salt & pepper com o prbabilidade = .5
sp_05 = salt_pepper(img_gs,0.5)



