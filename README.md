
# 🧰 Super-Resolution Toolkit

![Banner](assets/banner.png)

[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=flat-square)](https://opencv.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Enabled-red?style=flat-square)](https://streamlit.io/)
![CLI + WebUI](https://img.shields.io/badge/Interface-CLI+WebUI-blue?style=flat-square)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)
![Made with Love](https://img.shields.io/badge/Made%20with-%E2%9D%A4-lightpink)
[![By HeleenaRobert](https://img.shields.io/badge/By-HeleenaRobert-purple?logo=github)](https://github.com/HeleenaRobert)

A practical toolkit to upscale low-resolution images using deep learning super-resolution models powered by OpenCV.  

Includes a **CLI utility** for batch enhancement and a **Streamlit app** with image upload support.

---

## ⚙️ Overview

This toolkit allows users to upscale images easily:

- 📂 Input folder with images → CLI enhancement
- 🖼️ Upload images → upscale instantly in browser

Built to be flexible, minimal, and beginner-friendly.

---

## 🚀 Key Features

- 🧠 Choose from 4 state-of-the-art models:
  - **EDSR**, **ESPCN**, **FSRCNN**, **LapSRN**
- 🔢 Select scale factors: `x2`, `x3`, `x4` (or `x8` for LapSRN)
- 🖼️ Image upload support via Streamlit for quick enhancement
- 📦 Lightweight CLI mode for folder-based image processing

---

## 📂 Folder Structure

```bash
super-resolution-toolkit/
│
├── assets/                      # Output samples (CLI + Streamlit)
│   ├── banner.png
│   ├── sample_cli_output.png
│   └── sample_streamlit_output.png
│
├── input/                       # Sample low-res input image for CLI demo
│   └── sample_input.jpg
│ 
├── output/                      # Output images are saved here
│
├── models/                      # Pre-trained model files (.pb)
│   ├── edsr/    
│   │   ├── EDSR_x2.pb
│   │   ├── EDSR_x3.pb
│   │   └── EDSR_x4.pb
│   │ 
│   ├── espcn/    
│   │   ├── ESPCN_x2.pb
│   │   ├── ESPCN_x3.pb
│   │   └── ESPCN_x4.pb
│   │ 
│   ├── fsrcnn/  
│   │   ├── FSRCNN_x2.pb
│   │   ├── FSRCNN_x3.pb
│   │   └── FSRCNN_x4.pb
│   │ 
│   └── lapsrn/   
│       ├── LapSRN_x2.pb
│       ├── LapSRN_x4.pb
│       └── LapSRN_x8.pb
│
├── utils/
│   ├── user_utils.py            # CLI-specific helpers
│   └── visualizer.py            # Visualization functions for outputs
│
├── cli_super_resolution.py      # CLI tool for folder-based input/output
├── streamlit_app.py             # Web UI: Upload-based enhancement
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🖥️ CLI Usage

Place input images inside `input/` folder, add image path in program and run:

```bash
python cli_super_resolution.py
```

You can select:

- Model type (edsr, espcn, etc.)
- Scale factor (`x2`, `x3`, `x4`)
- Output will be saved in `output/`

---

## 🌐 Streamlit App

Launch the web interface:

```bash
streamlit run streamlit_app.py
```

- **Upload Image**: Browse and upscale images directly in your browser.

---

## 🧠 Models Info

These models are loaded from the `models/` directory:

- **EDSR**: `EDSR_x2.pb`, `EDSR_x3.pb`, `EDSR_x4.pb`
- **ESPCN**: `ESPCN_x2.pb`, `ESPCN_x3.pb`, `ESPCN_x4.pb`
- **FSRCNN**: `FSRCNN_x2.pb`, `FSRCNN_x3.pb`, `FSRCNN_x4.pb`
- **LapSRN**: `LapSRN_x2.pb`, `LapSRN_x4.pb`, `LapSRN_x8.pb`

---

## 🧪 Output Examples

### CLI Output

 ![CLI Output](assets/sample_cli_output.png)

### Streamlit Output

 ![Web Output](assets/sample_streamlit_output.png)

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

---

## 🪪 License

This project is released under the [MIT License](LICENSE).

---

## 🙋‍♀️ Author

**Heleena Robert**  
[GitHub](https://github.com/HeleenaRobert)
