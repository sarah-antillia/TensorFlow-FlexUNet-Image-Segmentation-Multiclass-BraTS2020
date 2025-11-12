# Copyright 2025 antillia.com Toshiyuki Arai
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# 2025/11/11 ImageMaskDatasetGenerator.py

import os
import sys
import io
import shutil
import glob
import nibabel as nib
import numpy as np
from PIL import Image, ImageOps
import traceback

import cv2

class ImageMaskDatasetGenerator:

  def __init__(self, 
               input_dir  = "./", 
               output_dir = "./", 
               angle      = cv2.ROTATE_90_COUNTERCLOCKWISE, 
               resize     = 256):
    
    self.input_dir = input_dir 
    if not os.path.exists(self.input_dir):
      raise Exception("Not found " + input_dir)   

    if os.path.exists(output_dir):
      shutil.rmtree(output_dir)
    os.makedirs(output_dir)

    self.output_images_dir = os.path.join(output_dir, "images")
    self.output_masks_dir  = os.path.join(output_dir, "masks")

    os.makedirs(self.output_images_dir)
    os.makedirs(self.output_masks_dir)

    self.angle   = angle
    self.file_format     = ".png"
    self.RESIZE    = (resize, resize)
     
  def generate(self):
    index = 100000
    image_files = sorted(glob.glob(self.input_dir + "/*/*_flair.nii"))
    mask_files  = sorted(glob.glob(self.input_dir + "/*/*_seg.nii"))
    
    num_image_files = len(image_files)
    num_mask_files  = len(mask_files)

    print("=== num_image_files {}".format(num_image_files))   
    print("=== num_mask_files  {}".format(num_mask_files))   
    if  num_image_files !=   num_mask_files:
      print("Error: Unmatched image and mask files.")
    
    num = min(num_image_files, num_mask_files)
    print("num {}".format(num))
    #input("-----")
    for i in range(num):
      index += 1000

      image_file = image_files[i]
      mask_file  = mask_files[i]
      self.generate_mask_files(mask_file,   index) 
      self.generate_image_files(image_file, index) 

  def colorize_all(self, mask):
     h, w = mask.shape[:2]
     colorized = np.zeros((h, w, 3), dtype=np.float32)
     colorized[np.equal(mask, 1)]= (255,0,0)
     colorized[np.equal(mask, 2)]= (0,255,0)
     #colorized[np.equal(mask, 3)]= (0,0,255)
     colorized[np.equal(mask, 4)]= (0,0,255)
     #colorized[np.equal(mask, 5)]= (255,255,0)
     return colorized
  
  def normalize(self, image):
    min = np.min(image)/255.0
    max = np.max(image)/255.0
    scale = (max - min)
    if scale == 0:
      scale +=  1
    image = (image -min) / scale
    image = image.astype('uint8') 
    return image
  
  def generate_image_files(self, niigz_file, index):
    nii = nib.load(niigz_file)
    fdata  = nii.get_fdata()
    w, h, d = fdata.shape

    for i in range(d):
      img = fdata[:,:, i]
      filename  = str(index + i) + self.file_format

      filepath  = os.path.join(self.output_images_dir, filename)
      corresponding_mask_file = os.path.join(self.output_masks_dir, filename)
      if os.path.exists(corresponding_mask_file):
        #print("corresponding mask file exists {}".format(corresponding_mask_file))
        img = img*255
        img = img.astype('uint8') 
        img = cv2.resize(img, self.RESIZE)
        img = cv2.rotate(img, self.angle)
        cv2.imwrite(filepath, img)
        print("=== Saved {}".format(filepath))
      else:
        print("=== Skipped {}".format(filepath))

  def generate_mask_files(self, niigz_file, index ):
    print("generate mask_file {}".format(niigz_file))
    nii = nib.load(niigz_file)
    fdata  = nii.get_fdata()
    w, h, d = fdata.shape
    print(fdata.shape)
  
    for i in range(d):
      img = fdata[:,:, i]
      filename  = str(index + i) + self.file_format
      filepath  = os.path.join(self.output_masks_dir, filename)
      
      if img.any() >0:
        img = img.astype('uint8') 
        img = self.colorize_all(img)
        img = cv2.resize(img, self.RESIZE)          
        img = cv2.rotate(img, self.angle)
        cv2.imwrite(filepath, img)
        print("--- Saved {}".format(filepath))
      else:
        print("=== Skipped {}".format(filepath))


if __name__ == "__main__":
  try:  
    input_dir   = "./MICCAI_BraTS2020_TrainingData/" 
    output_dir  = "./BraTS2020-master/"

    angle       = cv2.ROTATE_90_COUNTERCLOCKWISE
    generator = ImageMaskDatasetGenerator(input_dir  = input_dir, 
                                          output_dir = output_dir, 
                                          angle = angle,
                                          resize = 256)
    generator.generate()
  except:
    traceback.print_exc()

 
