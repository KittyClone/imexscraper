# imsexscraper

A simple package for downloading images from `imx.to` galleries and packaging them into a ZIP file.
It automatically submits IMX's "Continue to your image" page before downloading each image.

## Installation

```bash
pip install imsexscraper
```

## Usage

```bash
imsexscraper https://imx.to/g/1ktrx
```

or with Python module mode:

```bash
python -m imexscraper https://imx.to/g/1ktrx
```

To specify an output folder:

```bash
imsexscraper https://imx.to/g/1ktrx -o my_gallery
```

## Python API

The installed distribution is named `imsexscraper`; the Python import package remains `imexscraper`.

```python
from imexscraper import download_gallery_to_zip
zip_path = download_gallery_to_zip('https://imx.to/g/1ktrx')
```

The package will download images from the gallery and save them in a zip archive named after the output folder.
