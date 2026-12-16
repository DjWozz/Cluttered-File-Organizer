<div align="center">
  <h1>Cluttered File Organizer</h1>
  <h3>A file organizer CLI for your messy folders.</h3>
  
  ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
  ![Windows](https://img.shields.io/badge/Windows-0078D6?style=flat&logo=windows&logoColor=white)
  ![Linux](https://img.shields.io/badge/Linux-000000?style=flat&logo=linux&logoColor=white)
  ![License](https://img.shields.io/github/license/DjWozz/Cluttered-File-Organizer)
</div>



## About

Cluttered File Organizer is a CLI tool designed to organize your folders, simplifying file organization across your specified folders.


## Features

**💫 Automatic File Organization** - Files are organized into categories according to their type.

**📑 Duplicate File Handling** - Detects and handles duplicate files, renaming them and reducing risk of data overwriting.

**🚧 Preview mode** - Allows you to see where your files are being moved to before moving them.

**🔍 Visualization** - See where your files are being moved to in real time.


## Installation

### Requirements
- Python 3.9 or newer
- Works on Windows, macOS and Linux

### Steps:
1 - Download the file
```bash
git clone https://github.com/DjWozz/Python-File-Organizer/tree/main
cd Cluttered-file-organizer.py
```

2 - View available command line actions
```bash
python Cluttered-file-organizer --help
```

## Usage:

```bash
python Cluttered-file-organizer <folder> <Optional: --Preview>
```

### Example

```bash
python Cluttered-file-organizer ~/Downloads/ -p
```
```
report.pdf > Documents
main.py > Code
IMG_0496.png > Images
Ignored temporary file: dataset.crdownload
--------------------+°+°+°+--------------------
Done! processed 3 files.
Skipped 1 file.
```
### Notes

- Temporary files and hidden files are always skipped and displayed in the terminal.
- If a file has the same name as one of the categories, the folder gets renamed (Example: "Documents folder").
- Always try --preview first on important folders.



## Contributions

Contributions are more than welcome! here is how you can contribute:

**Report bugs and errors** - Open issues and report any flaws.

**Submit pull requests** - That would make the application better and more complete.

**Suggest features** - Any suggestions for future features are welcome.

**Offer feedback** - Greatly appreciated.


