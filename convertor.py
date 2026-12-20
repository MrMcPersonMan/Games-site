#!/usr/bin/env python3
import base64
from pathlib import Path
import shutil

def insertB64(encodedString):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" style="position: fixed; top: 0; left: 0;">
          <foreignObject x="0" y="0" width="100%" height="100%">
            <body xmlns="http://www.w3.org/1999/xhtml">
            <meta content="width=device-width, initial-scale=1.0" name="viewport"></meta>
          <iframe style="position:fixed; top:0; left:0; bottom:0; right:0; width:100%; height:100%; border:none; margin:0; padding:0; overflow:hidden; z-index:999999;" id="test"></iframe>
                <script>let l = atob("{encodedString}"); var theIframe = document.getElementById("test"); theIframe.srcdoc = l;</script>
            </body>
          </foreignObject>
        </svg>'''

def processSingleFile(file, outputDirectory):
        stem = file.stem
        extension = file.suffix

        if outputDirectory.joinpath(stem + ".svg").is_file() or outputDirectory.joinpath(stem + extension).is_file():
            print(f"Skipping {file} because {stem}.svg already exists")
            return

        outputDirectory.mkdir(parents=True, exist_ok=True)

        if extension != ".html":
            print(f"Copying non html file {file} to {outputDirectory}")
            shutil.copy2(file, outputDirectory)
            return
        
        base64String = base64.b64encode(file.read_text(encoding="utf-8").encode("utf-8")).decode("utf-8")

        svgFile = outputDirectory / (stem + ".svg")

        svgFile.parent.mkdir(parents=True, exist_ok=True)

        svgFile.write_text(insertB64(base64String), encoding="utf-8")

        print(f"Created {svgFile} and placed in {outputDirectory}")

def processDirectory(directory,outputDirectory):
    for file in directory.iterdir():
        if file.is_file():
            processSingleFile(file, outputDirectory)
        elif file.is_dir():
            processDirectory(file, outputDirectory / file.name)

print("running")

script_dir = Path(__file__).resolve().parent

htmlDirectory = script_dir / "htmlFiles"
svgDirectory = script_dir / "svgFiles"

for file in htmlDirectory.iterdir():

    print(f"Processing {file}")


    if file.is_file():
        processSingleFile(file, svgDirectory)
        continue


    if file.is_dir():
        processDirectory(file, svgDirectory / file.name)
        continue

    

    print(f"Skipping {file} because it is not a file")





