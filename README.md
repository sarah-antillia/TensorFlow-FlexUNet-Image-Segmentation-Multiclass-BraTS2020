<h2>TensorFlow-FlexUNet-Image-Segmentation-Multiclass-BraTS2020 (2025/11/13)</h2>

Toshiyuki Arai<br>
Software Laboratory antillia.com<br>
<br>
This is the first experiment of Image Segmentation for Multiclass Brain Tumor 2020 (BraTS2020),
 based on our 
TensorFlowFlexUNet (TensorFlow Flexible UNet Image Segmentation Model for Multiclass) 
and a 256x256 pixels PNG 
<a href="https://drive.google.com/file/d/1GfuKgDgEFTJJA9ran184hoDP1vw0N6wq/view?usp=sharing">
BraTS2020-ImageMask-Dataset.zip
</a> with colorized masks, 
which was derived by us from Training subset in <br><br>
<a href="https://www.kaggle.com/datasets/awsaf49/brats20-dataset-training-validation">
BraTS2020 Dataset (Training + Validation)
</a>
<br>
<br>
<hr>
<b>Acutual Image Segmentation for 256x256 pixels Brain Tumor</b><br>
As shown below, the inferred masks predicted by our segmentation model trained on the 
PNG dataset appear similar to the ground truth masks, but they lack precision in certain areas.<br>
<b>rgb_map ( NCR/NET:blue,  ED:green,   ET:red) </b>
<br>
<table>
<tr>
<th>Input: image</th>
<th>Mask (ground_truth)</th>
<th>Prediction: inferred_mask</th>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/104091.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/104091.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/104091.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/106095.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/106095.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/106095.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/109066.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/109066.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/109066.png" width="320" height="auto"></td>
</tr>
</table>
<hr>
<h3>1. Dataset Citation</h3>
The dataset used here was derived from Training subset in <br><br>
<a href="https://www.kaggle.com/datasets/awsaf49/brats20-dataset-training-validation">
BraTS2020 Dataset (Training + Validation)
</a>
<br><br>
<b>About Dataset</b><br>
<b>Context</b><br>
BraTS has always been focusing on the evaluation of state-of-the-art methods for the segmentation of brain tumors 
in multimodal magnetic resonance imaging (MRI) scans. BraTS 2020 utilizes multi-institutional pre-operative MRI 
scans and primarily focuses on the segmentation (Task 1) of intrinsically heterogeneous 
(in appearance, shape, and histology) brain tumors, namely gliomas. <br>
Furthemore, to pinpoint the clinical relevance of this segmentation task, BraTS’20 also focuses on the prediction 
of patient overall survival (Task 2), and the distinction between pseudoprogression and true tumor 
recurrence (Task 3), via integrative analyses of radiomic features and machine learning algorithms. <br>
Finally, BraTS'20 intends to evaluate the algorithmic uncertainty in tumor segmentation (Task 4).
<br>
<br>
<b>Imaging Data Description</b><br>
All BraTS multimodal scans are available as NIfTI files (.nii.gz) and describe a) native (T1) and b) post-contrast 
T1-weighted (T1Gd), c) T2-weighted (T2), and d) T2 Fluid Attenuated Inversion Recovery (T2-FLAIR) volumes, 
and were acquired with different clinical protocols and various scanners from multiple (n=19) institutions, 
mentioned as data contributors here.
<br>

All the imaging datasets have been segmented manually, by one to four raters, following the same annotation protocol, <br>
and their annotations were approved by experienced neuro-radiologists. Annotations comprise <br>
the GD-enhancing tumor (ET — label 4), <br>
the peritumoral edema (ED — label 2), and <br>
the necrotic and non-enhancing tumor core (NCR/NET — label 1),<br>
 as described both in the BraTS 2012-2013 TMI paper and in the latest BraTS summarizing paper.<br>
  The provided data are distributed after their pre-processing, i.e., co-registered to the 
  same anatomical template, interpolated to the same resolution (1 mm^3) and skull-stripped
<br><br>
<b>Data Usage Agreement / Citations:</b><br>
You are free to use and/or refer to the BraTS datasets in your own research, provided that 
you always cite the following three manuscripts:
<br>
[1] B. H. Menze, A. Jakab, S. Bauer, J. Kalpathy-Cramer, K. Farahani, J. Kirby, et al. <br>
"The Multimodal Brain Tumor Image Segmentation Benchmark (BRATS)", <br>
IEEE Transactions on Medical Imaging 34(10), 1993-2024 (2015) DOI: 10.1109/TMI.2014.2377694<br>
[2] S. Bakas, H. Akbari, A. Sotiras, M. Bilello, M. Rozycki, J.S. Kirby, et al., <br>
"Advancing The Cancer Genome Atlas glioma MRI collections with expert segmentation labels and radiomic features",<br>
 Nature Scientific Data, 4:170117 (2017) DOI: 10.1038/sdata.2017.117<br>
[3] S. Bakas, M. Reyes, A. Jakab, S. Bauer, M. Rempfler, A. Crimi, et al., <br>
"Identifying the Best Machine Learning Algorithms for Brain Tumor Segmentation, 
Progression Assessment, and Overall Survival Prediction in the BRATS Challenge", <br>
arXiv preprint arXiv:1811.02629 (2018)
<br>
<br>
<b><i>
In addition, if there are no restrictions imposed from the journal/conference you submit your paper about citing "Data Citations", please be specific and also cite the following:
</b></i>
<br><br>
[4] S. Bakas, H. Akbari, A. Sotiras, M. Bilello, M. Rozycki, J. Kirby, et al., <br>
"Segmentation Labels and Radiomic Features for the Pre-operative Scans of the TCGA-GBM collection", <br>
The Cancer Imaging Archive, 2017. DOI: 10.7937/K9/TCIA.2017.KLXWJJ1Q<br>
[5] S. Bakas, H. Akbari, A. Sotiras, M. Bilello, M. Rozycki, J. Kirby, et al., <br>
"Segmentation Labels and Radiomic Features for the Pre-operative Scans of the TCGA-LGG collection",<br>
 The Cancer Imaging Archive, 2017. DOI: 10.7937/K9/TCIA.2017.GJQ7R0EF
<br>
<br>
<b>Licence</b><br>
<a href="https://creativecommons.org/publicdomain/zero/1.0/">
CC0: Public Domain
</a>
<br>
<br>
<h3>
<a id="2">
2 BraTS2020 ImageMask Dataset
</a>
</h3>
<h4>2.1 Download ImageMask Dataset</h4>
 If you would like to train this BraTS2020 Segmentation model by yourself,
 please download the dataset from the google drive 
<a href="https://drive.google.com/file/d/1GfuKgDgEFTJJA9ran184hoDP1vw0N6wq/view?usp=sharing">
BraTS2020-ImageMask-Dataset.zip</a><br>, expand the downloaded dataset, and put it under <b>./dataset</b> folder to be
<pre>
./dataset
└─BraTS2020
    ├─test
    │   ├─images
    │   └─masks
    ├─train
    │   ├─images
    │   └─masks
    └─valid
        ├─images
        └─masks
</pre>
<br>
<b>BraTS2020 Statistics</b><br>
<img src ="./projects/TensorFlowFlexUNet/BraTS2020/BraTS2020_Statistics.png" width="512" height="auto"><br>
<br>
As shown above, the number of images of train and valid datasets is large enough to use for a training set of our segmentation model.
<br>
<br>
<h4>2.2 ImageMask Dataset Derivation</h4>
The folder structure of MICCAI_BraTS2020_TrainingData is the following.<br>
<pre>
./MICCAI_BraTS2020_TrainingData
  ├─BraTS20_Training_001
  │  ├─BraTS20_Training_001_flair.nii
  │  ├─BraTS20_Training_001_seg.nii
  │  ├─BraTS20_Training_001_t1.nii
  │  ├─BraTS20_Training_001_t1ce.nii
  │  └─BraTS20_Training_001_t2.nii
...
  ├─BraTS20_Training_002
...
  └─BraTS20_Training_369
      ├─BraTS20_Training_369_flair.nii
      ├─BraTS20_Training_369_seg.nii
      ├─BraTS20_Training_369_t1.nii
      ├─BraTS20_Training_369_t1ce.nii
      └─BraTS20_Training_369_t2.nii
</pre>
We used <b>*_flair.nii</b> and <b>*_seg.nii</b> files under 
<b>./MICCAI_BraTS2020_TrainingData/BraTS20_Training*/</b> to generate the PNG dataset.<br>
We used the following two Python scripts to generate the dataset with colorized masks.<br>
<ul>
<li><a href="./generator/ImageMaskDatasetGenerator.py">ImageMaskDatasetGenerator.py</a></li>
<li><a href="./generator/split_master.py">split_master.py</a></li>
</ul>
We excluded all empty black masks and their corresponding images to generate our PNG dataset,
which were irrelevant to train our segmentation model, 
resized all images and masks to be 256x256 pixels from the original 240x240 pixels,
and used the following category and color mapping table to generate the colorized masks.
<br>
<br>
<table border="1" style="border-collapse: collapse;">

<tr><th>Index</th><th>Category</th><th>Color </th><th>BGR triplet</th></tr>
<tr>
<td>1</td><td>NCR/NET(Necrotic and Non-Enhancing Tumor Core)</td><td>blue</td><td>(255,0,0)</td><tr>
<td>2</td><td>ED(Peritumoral Edema)</td><td>green</td><td>(0,255,0)</td><tr>
<td>3</td><td>ET(GD-enhancing Tumor)</td><td>red</td><td>(0,0,255)</td><tr>
</table>
<br>

<h4>2.3 Image and Mask samples</h4>
<b>Train_images_sample</b><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/train_images_sample.png" width="1024" height="auto">
<br>
<b>Train_masks_sample</b><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/train_masks_sample.png" width="1024" height="auto">
<br>
<br>
<h3>
3 Train TensorFlowFlexUNet Model
</h3>
 We trained BraTS2020 TensorFlowFlexUNet Model by using the following
<a href="./projects/TensorFlowFlexUNet/BraTS2020/train_eval_infer.config"> <b>train_eval_infer.config</b></a> file. <br>
Please move to ./projects/TensorFlowFlexUNet/BraTS2020 and run the following bat file.<br>
<pre>
>1.train.bat
</pre>
, which simply runs the following command.<br>
<pre>
>python ../../../src/TensorFlowFlexUNetTrainer.py ./train_eval_infer.config
</pre>
<hr>

<b>Model parameters</b><br>
Defined a small <b>base_filters = 16 </b> and large <b>base_kernels = (7,7)</b> for the first Conv Layer of Encoder Block of 
<a href="./src/TensorFlowFlexUNet.py">TensorFlowFlexUNet.py</a> 
and a large num_layers (including a bridge between Encoder and Decoder Blocks).
<pre>
[model]
;You may specify your own UNet class derived from our TensorFlowFlexModel
model         = "TensorFlowFlexUNet"
generator     =  False
image_width    = 256
image_height   = 256
image_channels = 3
num_classes    = 4

base_filters   = 16
base_kernels   = (7,7)
num_layers     = 8
dropout_rate   = 0.05
dilation       = (1,1)
</pre>
<b>Learning rate</b><br>
Defined a very small learning rate.  
<pre>
[model]
learning_rate  = 0.00007
</pre>
<b>Loss and metrics functions</b><br>
Specified "categorical_crossentropy" and <a href="./src/dice_coef_multiclass.py">"dice_coef_multiclass"</a>.<br>
<pre>
[model]
loss           = "categorical_crossentropy"
metrics        = ["dice_coef_multiclass"]
</pre>
<b>Dataset class</b><br>
Specifed <a href="./src/ImageCategorizedMaskDataset.py">ImageCategorizedMaskDataset</a> class.<br>
<pre>
[dataset]
class_name    = "ImageCategorizedMaskDataset"
</pre>
<br>
<b>Learning rate reducer callback</b><br>
Enabled learing_rate_reducer callback, and a small reducer_patience.
<pre> 
[train]
learning_rate_reducer = True
reducer_factor     = 0.5
reducer_patience   = 4
</pre>
<b>Early stopping callback</b><br>
Enabled early stopping callback with patience parameter.
<pre>
[train]
patience      = 10
</pre>

<b>RGB Color map</b><br>
rgb color map dict for BraTS2020 1+3 classes.<br>
<pre>
[mask]
;l NCR/NET (nectrotic and non-enhancing tumor core)
;2 ED (peritumoral edema)
;3 ET (enhancing tumor)
;                    NCR/NET:blue,  ED:green,   ET:red
rgb_map = {(0,0,0):0,(0,0,255):1,(0,255,0):2, (255,0,0):3, }
</pre>

<b>Epoch change inference callback</b><br>
Enabled <a href="./src/EpochChangeInfereuncer.py">epoch_change_infer callback</a></b>.<br>
<pre>
[train]
epoch_change_infer       = True
epoch_change_infer_dir   =  "./epoch_change_infer"
num_infer_images         = 6
</pre>

By using this callback, on every epoch_change, the inference procedure can be called
 for 6 images in <b>mini_test</b> folder. This will help you confirm how the predicted mask changes 
 at each epoch during your training process.<br> <br> 

<b>Epoch_change_inference output at starting (epoch 1,2,3)</b><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/epoch_change_infer_at_start.png" width="1024" height="auto"><br>
<br>
<b>Epoch_change_inference output at middlepoint (epoch 19,20,21)</b><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/epoch_change_infer_at_middlepoint.png" width="1024" height="auto"><br>
<br>
<b>Epoch_change_inference output at ending (epoch 39,40,41)</b><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/epoch_change_infer_at_end.png" width="1024" height="auto"><br>
<br>
In this experiment, the training process was terminated at epoch 41.<br><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/train_console_output_at_epoch41.png" width="920" height="auto"><br>
<br>

<a href="./projects/TensorFlowFlexUNet/BraTS2020/eval/train_metrics.csv">train_metrics.csv</a><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/eval/train_metrics.png" width="520" height="auto"><br>

<br>
<a href="./projects/TensorFlowFlexUNet/BraTS2020/eval/train_losses.csv">train_losses.csv</a><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/eval/train_losses.png" width="520" height="auto"><br>

<br>
<h3>
4 Evaluation
</h3>
Please move to <b>./projects/TensorFlowFlexUNet/BraTS2020</b> folder,<br>
and run the following bat file to evaluate TensorFlowFlexUNet model for BraTS2020.<br>
<pre>
./2.evaluate.bat
</pre>
This bat file simply runs the following command.
<pre>
python ../../../src/TensorFlowFlexUNetEvaluator.py ./train_eval_infer.config
</pre>

Evaluation console output:<br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/evaluate_console_output_at_epoch41.png" width="920" height="auto">
<br><br>

<a href="./projects/TensorFlowFlexUNet/BraTS2020/evaluation.csv">evaluation.csv</a><br>
The loss (categorical_crossentropy) to this BraTS2020/test was low, and dice_coef_multiclass 
high as shown below.
<br>
<pre>
categorical_crossentropy,0.013
dice_coef_multiclass,0.9927
</pre>
<br>

<h3>
5 Inference
</h3>
Please move <b>./projects/TensorFlowFlexUNet/BraTS2020</b> folder<br>
,and run the following bat file to infer segmentation regions for images by the Trained-TensorFlowFlexUNet model for BraTS2020.<br>
<pre>
./3.infer.bat
</pre>
This simply runs the following command.
<pre>
python ../../../src/TensorFlowFlexUNetInferencer.py ./train_eval_infer.config
</pre>
<hr>
<b>mini_test_images</b><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/mini_test_images.png" width="1024" height="auto"><br>
<b>mini_test_mask(ground_truth)</b><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/mini_test_masks.png" width="1024" height="auto"><br>

<hr>
<b>Inferred test masks</b><br>
<img src="./projects/TensorFlowFlexUNet/BraTS2020/asset/mini_test_output.png" width="1024" height="auto"><br>
<br>
<hr>
<b>Enlarged images and masks of 256x256 pixels Brain Tumor</b><br>
As shown below, the inferred masks predicted by our segmentation model trained on the 
PNG dataset appear similar to the ground truth masks, but they lack precision in certain areas.<br>
rgb_map ( NCR/NET:blue,  ED:green,  ET:red)<br>
<table>
<tr>
<th>Image</th>
<th>Mask (ground_truth)</th>
<th>Inferred-mask</th>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/105105.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/105105.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/105105.png" width="320" height="auto"></td>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/106075.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/106075.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/106075.png" width="320" height="auto"></td>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/106095.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/106095.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/106095.png" width="320" height="auto"></td>
</tr>


<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/107045.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/107045.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/107045.png" width="320" height="auto"></td>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/109066.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/109066.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/109066.png" width="320" height="auto"></td>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/images/109085.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test/masks/109085.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/BraTS2020/mini_test_output/109085.png" width="320" height="auto"></td>
</tr>
</table>
<hr>
<br>
<h3>
References
</h3>
<b>1. Multimodal Brain Tumor Segmentation Challenge 2020: Data</b><br>
CBICA: Center for Biomedical Image Computing & Analytics<br>
<a href="https://www.med.upenn.edu/cbica/brats2020/data.html">
https://www.med.upenn.edu/cbica/brats2020/data.html</a>
<br>
<br>

<b>2. TensorFlow-FlexUNet-Image-Segmentation-Model</b><br>
Toshiyuki Arai antillia.com<br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model
</a>
<br>
<br>
<b>3. TensorFlow-FlexUNet-Image-Segmentation-Multiclass-Brain-Hemorrhage</b><br>
Toshiyuki Arai antillia.com<br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Multiclass-Brain-Hemorrhage">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Multiclass-Brain-Hemorrhage
</a>

