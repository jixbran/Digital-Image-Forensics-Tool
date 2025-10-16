# 🕵️‍♂️ Digital Image Forensics Tool

A web-based tool built with Python and Streamlit to analyze digital images for signs of manipulation. This project was created to explore common techniques used in digital forensics and to build a practical, portfolio-ready application.

## Features

This tool provides a suite of forensic analysis techniques:

- **📝 Metadata (EXIF) Analysis:** Extracts and displays all hidden metadata from the image file, such as camera model, date taken, and software used.
- **🎨 Error Level Analysis (ELA):** Highlights areas of an image with different compression levels, which can reveal spliced or edited sections.
- **🔊 Noise Analysis:** Isolates and displays the camera sensor's noise pattern. Inconsistencies in the noise can indicate that parts of the image came from different sources.
- **🔑 JPEG Quantization Table Analysis:** Extracts the compression tables used to save the JPEG, which act as a "fingerprint" for the software (e.g., Photoshop vs. an iPhone camera).

## Screenshots

Here is a preview of the tool's interface and the output of each analysis feature.

#### **1. Main Upload Page**

The user is prompted to upload an image file for analysis.
![File Upload Screen](screenshots/upload-page.png)

---

#### **2. Metadata (EXIF) Analysis Result**

The tool successfully extracts and displays the hidden EXIF data from an original photo.
![Metadata Analysis Result](screenshots/feature-metadata.png)

---

#### **3. Error Level Analysis (ELA) Result**

The ELA map shows a uniform compression level, suggesting the image is authentic.
![Error Level Analysis Result](screenshots/feature-ela.png)

---

#### **4. Noise Analysis Result**

The noise map displays a consistent texture, indicating the image likely comes from a single source.
![Noise Analysis Result](screenshots/feature-noise.png)

---

#### **5. JPEG Quantization Table Result**

The tool extracts the two quantization tables that act as the software's "fingerprint."
![JPEG Quantization Table Result](screenshots/feature-quantization.png)

## How to Run Locally

1.  Clone the repository:
    `git clone <your-repo-url-here>`
2.  Navigate into the project directory:
    `cd <your-repo-folder-name>`
3.  Install the required libraries:
    `pip install -r requirements.txt`
4.  Run the Streamlit app:
    `python -m streamlit run app.py`
