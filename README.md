# Automated ID Card Isolation, Rectification, and Regional Extraction

# Project Overview

This project implements an end-to-end **Computer Vision pipeline** using **Python** and **OpenCV** to automatically detect an ID card from an image, correct its perspective, and extract important regions such as the portrait and information fields.

The pipeline is designed to handle images where the ID card is placed at different angles on a surface. Through image preprocessing, edge detection, contour analysis, homography, and perspective transformation, the system produces a clean, front-facing view of the document suitable for further processing such as OCR or identity verification.


# Features

* Automatic ID card detection from a raw image
* Noise reduction using Median Filtering
* Edge detection using the Canny algorithm
* Contour detection and document localization
* Perspective correction using Homography
* High-quality image rectification
* Region of Interest (ROI) extraction

  * Portrait
  * Information section
* Clean modular implementation using OpenCV

---

# Technologies Used

* Python 3.x
* OpenCV (cv2)
* NumPy
* Matplotlib (for visualization)

---


## ⚙️ Pipeline Workflow

### 1. Image Acquisition

The pipeline begins by loading the input image containing an ID card placed on a flat surface.

---

### 2. Image Preprocessing

The image is converted to grayscale to simplify further processing.

A **3 × 3 Median Blur** is then applied to remove impulse noise while preserving strong document boundaries.

**Why Median Blur?**

* Removes salt-and-pepper noise
* Preserves sharp document edges
* Prevents thin text and document corners from being blurred
* Improves contour detection accuracy

```python
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blur = cv2.medianBlur(gray, 3)
```

---

### 3. Edge Detection

The Canny Edge Detector identifies significant document boundaries.

Parameters used:

```python
threshold1 = 100
threshold2 = 200
```

These thresholds provide a reliable balance between noise suppression and edge continuity.

---

### 4. Contour Detection

Contours are extracted from the edge image.

The largest quadrilateral contour is assumed to represent the ID card.

This contour becomes the basis for perspective transformation.

---

### 5. Perspective Rectification

A homography matrix is computed using the four detected corner points.

The image is warped into a front-facing view using:

```python
cv2.warpPerspective()
```

Output size:

```
800 × 500 pixels
```

This closely matches the aspect ratio of standard ISO/IEC 7810 ID-1 cards.

---

### 6. Interpolation

Perspective transformation uses:

```python
cv2.INTER_CUBIC
```

Reasons for choosing cubic interpolation:

* Produces smoother edges
* Preserves small text
* Reduces aliasing artifacts
* Maintains facial image quality

---

### 7. Region Extraction

After rectification, fixed Regions of Interest (ROIs) can be extracted, including:

* Portrait photograph
* Personal information section
* Other document fields (depending on the card layout)

These regions can later be used for:

* OCR
* Face recognition
* Document verification
* Information extraction

---



## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Automated-ID-Card-Scanner.git

cd Automated-ID-Card-Scanner
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the pipeline:

```bash
python scanner_pipeline.py
```

The processed images will be saved inside the **output/** directory.

---

## 📈 Future Improvements

* Automatic OCR integration using Tesseract
* Face detection and cropping
* Support for multiple document formats
* Automatic orientation correction
* QR code and barcode detection
* Deep learning-based document detection (YOLO/Faster R-CNN)
* Real-time webcam scanning
* Mobile deployment

---

## 🎯 Applications

* Identity verification systems
* Digital document management
* KYC automation
* Banking applications
* University admission systems
* Attendance management
* Government e-services
* OCR preprocessing pipelines

