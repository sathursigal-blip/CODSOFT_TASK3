# Image Captioning AI

## Project Description

This project is an AI-based Image Captioning application developed using Python and a pre-trained BLIP model.

The application accepts an image from the user, analyses its visual content and automatically generates a meaningful text description.

It combines Computer Vision and Natural Language Processing (NLP) to convert visual information into human-readable captions.

## Objectives

- To generate textual descriptions from input images.
- To understand the application of pre-trained AI models.
- To explore image processing and natural language generation.
- To understand how Computer Vision and NLP work together.

## Technologies Used

- Python 3
- PyTorch
- Hugging Face Transformers
- Pillow (PIL)
- BLIP Pre-trained Model

## AI Model

This project uses the **BLIP (Bootstrapping Language-Image Pre-training)** model developed by Salesforce.

Model used:

`Salesforce/blip-image-captioning-base`

The model is pre-trained and used to generate captions without training a new model from scratch.

## How It Works

1. The user provides an image path.
2. The PIL library opens the image.
3. The BLIP processor prepares the image in PyTorch tensor format.
4. The pre-trained BLIP model analyses the processed image.
5. The model generates a textual caption.
6. The processor decodes the output into readable text.
7. The generated caption is displayed to the user.

## Features

- Automatic image caption generation.
- Uses a pre-trained BLIP model.
- Accepts image paths from the user.
- Generates natural-language descriptions.
- Handles missing image files and other errors.

## Installation

Install the required Python libraries:

```bash
pip install torch transformers pillow
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install the required libraries.
4. Run the Python program:

```bash
python task_3.py
```

5. Enter the image path when prompted.

Example:

```text
images/dog.jpg
```

6. The AI model generates and displays a caption.

## Sample Output

```text
===== IMAGE CAPTIONING AI =====

Enter the image path: images/dog.jpg

Generated Caption:
A dog playing in the grass.
```

*The actual caption depends on the input image.*

## Project Structure

```text
CODSOFT_TASK3/
│
├── task_3.py
├── README.md
│
├── images/
│   └── dog.jpg
│
└── screenshots/
    ├── test1.png
    ├── test2.png
    ├── test3.png
    └── test4.png
```

## Learning Outcomes

Through this project, I learned:

- Basics of Computer Vision.
- Natural Language Generation.
- Working with pre-trained AI models.
- Image processing using PIL.
- Working with PyTorch tensors.
- Using Hugging Face Transformers.
- Generating captions from images using AI.

## Internship

This project was completed as part of **Task 3 – Image Captioning AI** in the CodSoft Artificial Intelligence Virtual Internship.