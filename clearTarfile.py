import tarfile
from pathlib import Path
import shutil

#tarfile settup
path = Path('/Users/rishi/Desktop/PROJECTS/10kdata/filings')
output_dir = Path("/Users/rishi/Desktop/PROJECTS/10kdata/clean_filings")
output_dir.mkdir(exist_ok=True)
files = []

#htm extraction setup
sourcedir=Path("/Users/rishi/Desktop/PROJECTS/10kdata/clean_filings")
targetdir=Path("/Users/rishi/Desktop/PROJECTS/10kdata/10ks")
targetdir.mkdir(exist_ok=True)

#tarfile extraction to /clean_filings
for file in path.iterdir():
    if file.is_file() and file.suffix== ".tar":
        extract_path = output_dir / file.stem

        if extract_path.exists():
            print(f"Skipping {file.name} (already extracted)")
            continue

        print(f"Extracting {file.name}...")
        files.append(file.name)

        with tarfile.open(file) as tar:
            tar.extractall(output_dir / file.stem)


#main 10k extraction (to /10ks)
for filing in sourcedir.iterdir():
    if not filing.is_dir():
        continue

    htmlFiles = [
        f for f in filing.glob("*.htm")
        if not f.name.startswith("R")
        and "ex" not in f.name.lower()
        and f.stat().st_size > 50_000
    ]

    if not htmlFiles:
        continue

    main_file = max(htmlFiles, key=lambda f: f.stat().st_size)
    destFolder = targetdir / filing.name
    destFolder.mkdir(exist_ok=True)

    dest_file = destFolder / main_file.name
    if dest_file.exists():
        continue

    shutil.copy(main_file, destFolder / main_file.name)
    print(f"Copied {main_file.name} from {filing.name}")