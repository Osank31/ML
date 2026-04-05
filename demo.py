import os
from ocr import ocr
import time
import shutil
import numpy as np
from PIL import Image, UnidentifiedImageError
from glob import glob

def single_pic_proc(image_file):
    image = np.array(Image.open(image_file).convert('RGB'))
    result, image_framed = ocr(image)
    return result, image_framed

if __name__ == '__main__':
    # Accept common image formats
    image_files = []
    for ext in ['*.png', '*.jpg', '*.jpeg', '*.bmp', '*.tiff']:
        image_files.extend(glob(os.path.join('./test_images', ext)))
    
    result_dir = './test_result'
    if os.path.exists(result_dir):
        shutil.rmtree(result_dir)
    os.mkdir(result_dir)

    for image_file in sorted(image_files):
        try:
            t = time.time()
            result, image_framed = single_pic_proc(image_file)

            filename = os.path.basename(image_file)
            name, ext = os.path.splitext(filename)

            output_file = os.path.join(result_dir, filename)
            txt_file = os.path.join(result_dir, name + '.txt')

            Image.fromarray(image_framed).save(output_file)

            with open(txt_file, 'w', encoding='utf-8') as txt_f:
                for key in result:
                    txt_f.write(result[key][1] + '\n')

            print(f"Processed {filename} in {time.time() - t:.3f}s")
            print("Recognition Result:")
            for key in result:
                print(result[key][1])
            print("-" * 40)

        except UnidentifiedImageError:
            print(f"Skipped {image_file}: not a valid image")
        except Exception as e:
            print(f"Error processing {image_file}: {e}")