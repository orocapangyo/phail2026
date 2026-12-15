import numpy as np


def grid(image):
    if image.ndim!=3 or image.shape[-1]!=3 or image.dtype!=np.uint8:
        raise ValueError('expected RGB')
    h,w=image.shape[:2]
    if h<9 or w<16:
        raise ValueError('small frame')
    r=h//9
    c=w//16
    blocks=image[:9*r,:16*c].reshape(9,r,16,c,3)
    return np.rint(blocks.sum(axis=1,dtype=np.float32).sum(axis=2,dtype=np.float32)/(r*c)).astype(np.uint8)
