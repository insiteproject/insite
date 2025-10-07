#!/usr/bin/env python3

import os
import sys
import json
import re
import subprocess
import shutil
from pathlib import Path
from typing import List, Tuple, Optional
import requests
from urllib.parse import urlparse

SIZE_CAP_GB = float('inf')

class ZenodoDownloader:
    def __init__(self, record_id: str):
        self.record_id = record_id
        self.record_dir = Path(f"data/zenodo/{record_id}")
        self.data_dir = self.record_dir / "data"
        self.papers_dir = self.record_dir / "papers"
        self.max_extraction_depth = 10
        
        # Create directories
        self.record_dir.mkdir(parents=True, exist_ok=True)
        self.data_dir.mkdir(exist_ok=True)
        self.papers_dir.mkdir(exist_ok=True)
    
    def extract_record_id(self, input_str: str) -> str:
        """Extract record ID from various input formats."""
        # Plain number
        if re.match(r'^\d+$', input_str):
            return input_str
        
        # https://zenodo.org/records/15628321 format
        match = re.search(r'zenodo\.org/records/(\d+)', input_str)
        if match:
            return match.group(1)
        
        # https://zenodo.org/api/records/8140861 format
        match = re.search(r'zenodo\.org/api/records/(\d+)', input_str)
        if match:
            return match.group(1)
        
        # Try to extract any number from the end
        match = re.search(r'\d+$', input_str)
        if match:
            return match.group(0)
        
        raise ValueError(f"❌ Could not extract record ID from input: {input_str}")
    
    def is_compressed_file(self, filename: str) -> bool:
        """Check if a file is compressed."""
        compressed_extensions = {
            '.zip', '.tar.gz', '.tgz', '.tar.bz2', '.tbz2', 
            '.tar.xz', '.txz', '.tar', '.gz', '.bz2', '.xz', '.7z', '.rar'
        }
        
        filename_lower = filename.lower()
        for ext in compressed_extensions:
            if filename_lower.endswith(ext):
                return True
        return False
    
    def get_extraction_command(self, filepath: Path, extract_dir: Path) -> Optional[List[str]]:
        """Get the appropriate extraction command for a file."""
        filename = filepath.name.lower()
        
        # Ensure extract directory exists
        extract_dir.mkdir(parents=True, exist_ok=True)
        
        if filename.endswith('.zip'):
            if shutil.which('unzip'):
                return ['unzip', '-q', str(filepath), '-d', str(extract_dir)]
        
        elif filename.endswith(('.tar.gz', '.tgz')):
            return ['tar', '-xzf', str(filepath), '-C', str(extract_dir)]
        
        elif filename.endswith(('.tar.bz2', '.tbz2')):
            return ['tar', '-xjf', str(filepath), '-C', str(extract_dir)]
        
        elif filename.endswith(('.tar.xz', '.txz')):
            return ['tar', '-xJf', str(filepath), '-C', str(extract_dir)]
        
        elif filename.endswith('.tar'):
            return ['tar', '-xf', str(filepath), '-C', str(extract_dir)]
        
        elif filename.endswith('.gz'):
            if shutil.which('gunzip'):
                output_file = extract_dir / filepath.stem
                return ['gunzip', '-c', str(filepath)], output_file
        
        elif filename.endswith('.bz2'):
            if shutil.which('bunzip2'):
                output_file = extract_dir / filepath.stem
                return ['bunzip2', '-c', str(filepath)], output_file
        
        elif filename.endswith('.xz'):
            if shutil.which('xz'):
                output_file = extract_dir / filepath.stem
                return ['xz', '-dc', str(filepath)], output_file
        
        elif filename.endswith('.7z'):
            if shutil.which('7z'):
                return ['7z', 'x', str(filepath), f'-o{extract_dir}']
        
        elif filename.endswith('.rar'):
            if shutil.which('unrar'):
                return ['unrar', 'x', str(filepath), str(extract_dir) + '/']
        
        return None
    
    def extract_file(self, filepath: Path, depth: int = 0) -> bool:
        """Extract a compressed file recursively."""
        if depth > self.max_extraction_depth:
            print(f"❌ Maximum extraction depth ({self.max_extraction_depth}) reached for {filepath.name}")
            return False
        
        filename = filepath.name
        base_name = filepath.stem
        
        # Handle compound extensions
        if filename.lower().endswith(('.tar.gz', '.tar.bz2', '.tar.xz')):
            base_name = Path(base_name).stem
        
        # For single-file compression (gz, bz2, xz), extract to parent directory
        if filename.lower().endswith(('.gz', '.bz2', '.xz')) and not filename.lower().endswith(('.tar.gz', '.tar.bz2', '.tar.xz')):
            extract_dir = filepath.parent
        else:
            # For archives, extract to a subdirectory
            extract_dir = filepath.parent / base_name
        
        print(f"Extracting {filename} (depth: {depth})...")
        
        extraction_cmd = self.get_extraction_command(filepath, extract_dir)
        if not extraction_cmd:
            print(f"❌ Unknown compression format for {filename}, skipping extraction")
            return False
        
        try:
            # Handle single-file compression with output redirection
            if isinstance(extraction_cmd, tuple) and len(extraction_cmd) == 2:
                cmd, output_file = extraction_cmd
                with open(str(output_file), 'wb') as f:
                    result = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, check=True)
                print(f"Extracted {filename} to {output_file}")
            else:
                result = subprocess.run(extraction_cmd, stderr=subprocess.PIPE, check=True, 
                                      stdout=subprocess.DEVNULL if not filename.endswith('.7z') else None)
                print(f"Extracted {filename} to {extract_dir}")
            
            # Look for nested compressed files
            if filename.lower().endswith(('.gz', '.bz2', '.xz')) and not filename.lower().endswith(('.tar.gz', '.tar.bz2', '.tar.xz')):
                # For single files, check if the extracted file is also compressed
                if isinstance(extraction_cmd, tuple) and len(extraction_cmd) == 2:
                    _, output_file = extraction_cmd
                    if output_file.exists() and self.is_compressed_file(output_file.name):
                        self.extract_file(output_file, depth + 1)
            else:
                self.extract_nested_files(extract_dir, depth + 1)
            
            # Remove the compressed file after successful extraction
            try:
                filepath.unlink()
                print(f"Removed compressed file: {filename}")
            except Exception as e:
                print(f"❌ Failed to remove compressed file {filename}: {str(e)}")
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to extract {filename}: {e.stderr.decode() if e.stderr else str(e)}")
            return False
        except Exception as e:
            print(f"❌ Error extracting {filename}: {str(e)}")
            return False
    
    def extract_nested_files(self, search_dir: Path, depth: int):
        """Find and extract nested compressed files."""
        print(f"Searching for nested compressed files in {search_dir} (depth: {depth})...")
        
        # Find all compressed files recursively
        compressed_patterns = [
            '**/*.zip', '**/*.tar.gz', '**/*.tgz', '**/*.tar.bz2', '**/*.tbz2',
            '**/*.tar.xz', '**/*.txz', '**/*.tar', '**/*.gz', '**/*.bz2', 
            '**/*.xz', '**/*.7z', '**/*.rar'
        ]
        
        for pattern in compressed_patterns:
            for compressed_file in search_dir.glob(pattern):
                if compressed_file.is_file():
                    # Skip macOS metadata files
                    if compressed_file.name.startswith('._') or '__MACOSX' in str(compressed_file):
                        print(f"Skipping macOS metadata file: {compressed_file.name}")
                        continue
                    print(f"Found nested compressed file: {compressed_file.name}")
                    self.extract_file(compressed_file, depth)
    
    def download_record(self) -> bool:
        """Download the Zenodo record JSON."""
        record_url = f"https://zenodo.org/api/records/{self.record_id}"
        record_file = self.record_dir / "record.json"
        
        print(f"Downloading Zenodo record...")
        
        try:
            response = requests.get(record_url)
            response.raise_for_status()
            
            with open(record_file, 'w') as f:
                json.dump(response.json(), f, indent=2)
            
            print(f"Record saved to: {record_file}")
            return True
            
        except requests.RequestException as e:
            print(f"❌ Failed to download record: {str(e)}")
            return False
    
    def download_data_files(self):
        """Download data files from the record."""
        record_file = self.record_dir / "record.json"
        files_csv = self.record_dir / "files.csv"
        
        if not record_file.exists():
            print(f"❌ Record file not found: {record_file}")
            return
        
        with open(record_file, 'r') as f:
            record_data = json.load(f)
        
        print("Downloading data files...")
        
        # Create CSV header
        with open(files_csv, 'w') as f:
            f.write("filename,size_bytes,size_gb,download_status\n")
        
        files = record_data.get('files', [])
        for file_info in files:
            filename = file_info['key']
            size = file_info['size']
            download_url = file_info['links']['self']
            size_gb = size / (1024 ** 3)
            
            print(f"Found file: {filename} ({size_gb:.2f} GB)")
            
            file_path = self.data_dir / filename
            
            # Check if file already exists
            if file_path.exists():
                print(f"File {filename} already downloaded, skipping")
                status = "already_downloaded"
            
            # Check file size limit (5GB)
            elif size_gb > SIZE_CAP_GB:
                print(f"❌ Ignoring {filename} - file too large ({size_gb:.2f} GB > {SIZE_CAP_GB} GB)")
                status = "ignored_too_large"
            
            else:
                print(f"Downloading {filename}...")
                
                # Try aria2c first, fallback to requests
                if self.download_with_aria2c(download_url, file_path):
                    print(f"Successfully downloaded: {filename}")
                    status = "downloaded"
                    
                # elif self.download_with_requests(download_url, file_path):
                #     print(f"Successfully downloaded: {filename}")
                #     status = "downloaded"
                else:
                    print(f"❌ Failed to download: {filename}")
                    status = "failed"
            
            # Write to CSV
            with open(files_csv, 'a') as f:
                f.write(f"{filename},{size},{size_gb:.2f},{status}\n")
    
    def download_with_aria2c(self, url: str, filepath: Path) -> bool:
        """Download file using aria2c."""
        if not shutil.which('aria2c'):
            return False
        
        try:
            cmd = [
                'aria2c', '-x', '16', '-s', '16', 
                '-d', str(filepath.parent), 
                '-o', filepath.name, 
                url
            ]
            subprocess.run(cmd, check=True)
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ aria2c download error: {str(e)}")
            return False
    
    # def download_with_requests(self, url: str, filepath: Path) -> bool:
    #     """Download file using requests."""
    #     try:
    #         response = requests.get(url, stream=True)
    #         response.raise_for_status()
            
    #         with open(filepath, 'wb') as f:
    #             for chunk in response.iter_content(chunk_size=8192):
    #                 f.write(chunk)
    #         return True
    #     except requests.RequestException:
    #         return False
    
    def extract_paper_links(self):
        """Extract paper links using llmcli."""
        record_file = self.record_dir / "record.json"
        links_csv = self.record_dir / "links.csv"
        
        if not record_file.exists():
            print(f"❌ Record file not found: {record_file}")
            return
        
        print("Extracting paper links using llmcli...")
        
        with open(record_file, 'r') as f:
            json_content = f.read()
        
        prompt = f"""Please analyze this Zenodo record JSON and extract all DOI links that appear to be associated with research papers for this dataset. Look in fields like 'related_identifiers', 'references', 'description', etc. For each DOI found, provide:
1. The DOI URL
2. The JSON path where it was found (using jq-style notation like .related_identifiers[0].identifier)
3. A brief description of why this appears to be a paper DOI

Format your response as a simple list, one DOI per line in this format:
DOI_URL|JSON_PATH|DESCRIPTION

Only include DOIs that clearly appear to be research papers, not datasets or other resources.

Here is the JSON data:
{json_content}"""
        
        try:
            result = subprocess.run([
                'llmcli', '--model', 'sonnet', '-p', prompt,
                '--system', 'You are a helpful assistant that extracts structured information from JSON data.'
            ], capture_output=True, text=True, check=True)
            
            links_output = result.stdout
            print("LLM response:")
            print(links_output)
            
            # Create CSV header
            with open(links_csv, 'w') as f:
                f.write("doi,json_path,description,downloaded_file\n")
            
            # Process each link
            for line in links_output.strip().split('\n'):
                if '|' not in line or not line.strip().startswith('http'):
                    continue
                
                parts = line.split('|', 2)
                if len(parts) != 3:
                    continue
                
                doi_url, json_path, description = parts
                print(f"Processing DOI: {doi_url}")
                
                # Generate filename from DOI
                filename = re.sub(r'https?://', '', doi_url)
                filename = re.sub(r'[/\\:*?"<>|]', '_', filename)
                filename = f"{filename}.pdf"
                
                full_path = self.papers_dir / filename
                
                # Try to download with Playwright
                print(f"Attempting to download paper: {doi_url}")
                downloaded_file = "None"
                
                if shutil.which('playwright'):
                    try:
                        subprocess.run([
                            'playwright', 'pdf', doi_url, str(full_path)
                        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        print(f"Successfully downloaded: {full_path}")
                        downloaded_file = filename
                    except subprocess.CalledProcessError:
                        print(f"❌ Failed to download: {doi_url}")
                else:
                    print(f"❌ Playwright not found, skipping download")
                
                # Add to CSV (escape commas in description)
                escaped_desc = description.replace(',', ';')
                with open(links_csv, 'a') as f:
                    f.write(f"{doi_url},{json_path},{escaped_desc},{downloaded_file}\n")
        
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to run llmcli: {str(e)}")
        except FileNotFoundError:
            print(f"❌ llmcli not found, skipping paper extraction")
    
    def cleanup_macos_dirs(self):
        """Clean up __MACOS directories and metadata files."""
        print("Cleaning up __MACOS directories and metadata files...")
        
        # Remove __MACOS directories
        for macos_dir in self.record_dir.rglob("__MACOS*"):
            if macos_dir.is_dir():
                shutil.rmtree(macos_dir)
        
        # Remove ._ metadata files
        for metadata_file in self.record_dir.rglob("._*"):
            if metadata_file.is_file():
                metadata_file.unlink()
        
        # Remove .DS_Store files
        for ds_store_file in self.record_dir.rglob(".DS_Store"):
            if ds_store_file.is_file():
                ds_store_file.unlink()
        
        print("Cleanup completed")
    
    def print_summary(self):
        """Print download summary."""
        files_csv = self.record_dir / "files.csv"
        links_csv = self.record_dir / "links.csv"
        
        print("\nProcess completed!")
        print(f"Record directory: {self.record_dir}")
        print(f"Data files summary: {files_csv}")
        print(f"Links summary: {links_csv}")
        print(f"Papers directory: {self.papers_dir}")
        
        # Show file summary
        if files_csv.exists():
            with open(files_csv, 'r') as f:
                lines = f.readlines()[1:]  # Skip header
            
            total_files = len(lines)
            downloaded_files = sum(1 for line in lines if line.strip().endswith(',downloaded'))
            ignored_files = sum(1 for line in lines if line.strip().endswith(',ignored_too_large'))
            
            print(f"Data files: Found {total_files} files, downloaded {downloaded_files}, ignored {ignored_files} (too large)")
        
        # Show links summary
        if links_csv.exists():
            with open(links_csv, 'r') as f:
                lines = f.readlines()[1:]  # Skip header
            
            total_links = len(lines)
            downloaded_count = sum(1 for line in lines if not line.strip().endswith(',None'))
            
            print(f"Paper links: Found {total_links} paper links, successfully downloaded {downloaded_count} papers")
    
    def run(self):
        """Run the complete download process."""
        print(f"Processing Zenodo record ID: {self.record_id}")
        
        if not self.download_record():
            return
        
        self.download_data_files()
        
        # Extract all compressed files after downloading
        print("\nExtracting all compressed files...")
        for file_path in self.data_dir.glob("*"):
            if file_path.is_file() and self.is_compressed_file(file_path.name):
                print(f"Extracting: {file_path.name}")
                self.extract_file(file_path)
        
        self.cleanup_macos_dirs()
        self.extract_paper_links()
        self.print_summary()


def main():
    if len(sys.argv) != 2:
        print("Usage: python 1_download_zenodo_record.py <zenodo_record_input>")
        print("Examples:")
        print("  python 1_download_zenodo_record.py 8140861")
        print("  python 1_download_zenodo_record.py https://zenodo.org/records/15628321")
        print("  python 1_download_zenodo_record.py https://zenodo.org/api/records/8140861")
        sys.exit(1)
    
    input_str = sys.argv[1]
    
    try:
        downloader = ZenodoDownloader("")
        record_id = downloader.extract_record_id(input_str)
        downloader.record_id = record_id
        downloader.record_dir = Path(f"data/zenodo/{record_id}")
        downloader.data_dir = downloader.record_dir / "data"
        downloader.papers_dir = downloader.record_dir / "papers"
        
        # Recreate directories with correct record_id
        downloader.record_dir.mkdir(parents=True, exist_ok=True)
        downloader.data_dir.mkdir(exist_ok=True)
        downloader.papers_dir.mkdir(exist_ok=True)
        
        downloader.run()
        
    except ValueError as e:
        print(str(e))
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n❌ Download interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
