import tensorflow as tf
import os

search_path = os.path.dirname(tf.__file__)
module_name = "image_preprocessing"

for root, dirs, files in os.walk(search_path):
    if any(module_name in file for file in files):
        print(os.path.join(root, module_name))

