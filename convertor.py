#!/usr/bin/env python3
import base64
from pathlib import Path

def insertB64(encodedString):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" style="position: fixed; top: 0; left: 0;">
        <style>[...]</style>
          <foreignObject x="0" y="0" width="100%" height="100%">
            <body xmlns="http://www.w3.org/1999/xhtml">
            <meta content="width=device-width, initial-scale=1.0" name="viewport"></meta>
          <iframe style="position:fixed; top:0; left:0; bottom:0; right:0; width:100%; height:100%; border:none; margin:0; padding:0; overflow:hidden; z-index:999999;" id="test"></iframe>
                <script>let l = atob("{encodedString}"); var theIframe = document.getElementById("test"); theIframe.srcdoc = l;</script>
            </body>
          </foreignObject>
              <script><![CDATA[...]]></script>
        </svg>'''


print("running")

script_dir = Path(__file__).resolve().parent

htmlDirectory = script_dir / "htmlFiles"
svgDirectory = script_dir / "svgFiles"

for file in htmlDirectory.iterdir():

    print(f"Processing {file}")
    
    if not file.is_file():
        print(f"Skipping {file} because it is not a file")
        continue

    stem = file.stem

    if svgDirectory.joinpath(stem + ".svg").is_file():
        print(f"Skipping {file} because {stem}.svg already exists")
        continue
    
    base64String = base64.b64encode(file.read_text(encoding="utf-8").encode("utf-8")).decode("utf-8")

    svgFile = script_dir / "svgFiles" / (stem + ".svg")

    svgFile.parent.mkdir(parents=True, exist_ok=True)

    svgFile.write_text(insertB64(base64String), encoding="utf-8")

    print(f"Created {svgFile}")


