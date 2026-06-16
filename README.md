# Pure NumPy Image Processor 📸

A lightweight Python script that converts RGB color images to high-quality grayscale from scratch.

Instead of relying on heavy computer vision frameworks like OpenCV, this project uses pure NumPy vectorization to manipulate image matrices directly at the pixel level.

## How it Works

Digital color images are represented as 3D NumPy arrays with a shape of `(Height, Width, Channels)`.

This script extracts the Red, Green, and Blue channels using multi-dimensional array slicing and applies the Luminosity Formula to compute the weighted average for each pixel:

Y = 0.299R + 0.587G + 0.114B

By leveraging NumPy's element-wise math (broadcasting), the entire matrix transformation happens instantly without a single slow Python loop.

## Setup

Install dependencies:

```bash
pip install numpy matplotlib
```

## Usage

1. Put an image named `input.jpg` inside the `images/` folder.

2. Run:

```bash
python main.py
```

3. The grayscale image will be generated as:

```
images/output_grayscale.jpg
```

## Concepts Used

- NumPy arrays
- Shape and dimensions
- Multi-dimensional slicing
- Vectorization
- Broadcasting
- Element-wise operations
- Image processing

## Project Structure

```
numpy-image-processor/
│
├── images/
│   ├── input.jpg
│   └── output_grayscale.jpg
│
├── main.py
└── README.md
```
##flowchart

                    START
                      │
                      ▼
          ┌────────────────────┐
          │ input.jpg in images│
          └────────────────────┘
                      │
                      ▼
          ┌────────────────────┐
          │ image_path =       │
          │ "images/input.jpg" │
          └────────────────────┘
                      │
                      ▼
          ┌────────────────────┐
          │ plt.imread()       │
          │ Load image into    │
          │ NumPy array        │
          └────────────────────┘
                      │
                      ▼
          ┌────────────────────┐
          │ Image shape        │
          │ (Height,Width,3)   │
          └────────────────────┘
                      │
                      ▼
          ┌────────────────────┐
          │ Extract channels   │
          │ R = img[:,:,0]     │
          │ G = img[:,:,1]     │
          │ B = img[:,:,2]     │
          └────────────────────┘
                      │
                      ▼
          ┌────────────────────┐
          │ Apply grayscale    │
          │ formula            │
          │                    │
          │ Gray =             │
          │ 0.299R + 0.587G +  │
          │ 0.114B             │
          └────────────────────┘
                      │
                      ▼
          ┌────────────────────┐
          │ Create grayscale   │
          │ matrix             │
          │ (Height,Width)     │
          └────────────────────┘
                      │
                      ▼
          ┌────────────────────┐
          │ plt.imsave()       │
          │ Save image as      │
          │ output_grayscale   │
          └────────────────────┘
                      │
                      ▼
                ┌────────┐
                │  END   │
                └────────┘