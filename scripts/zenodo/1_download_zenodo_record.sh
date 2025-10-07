#!/bin/bash

# Script to download Zenodo record and associated papers
# Usage: ./1_download_zenodo_record.sh <zenodo_record_url>

set -e

if [ $# -ne 1 ]; then
    echo "Usage: $0 <zenodo_record_input>"
    echo "Examples:"
    echo "  $0 8140861"
    echo "  $0 https://zenodo.org/records/15628321"
    echo "  $0 https://zenodo.org/api/records/8140861"
    exit 1
fi

INPUT="$1"

# Extract record ID from various input formats
if [[ "$INPUT" =~ ^[0-9]+$ ]]; then
    # Plain number
    RECORD_ID="$INPUT"
elif [[ "$INPUT" =~ zenodo\.org/records/([0-9]+) ]]; then
    # https://zenodo.org/records/15628321 format
    RECORD_ID="${BASH_REMATCH[1]}"
elif [[ "$INPUT" =~ zenodo\.org/api/records/([0-9]+) ]]; then
    # https://zenodo.org/api/records/8140861 format
    RECORD_ID="${BASH_REMATCH[1]}"
else
    # Try to extract any number from the end of the input
    RECORD_ID=$(echo "$INPUT" | grep -o '[0-9]\+$')
fi

if [ -z "$RECORD_ID" ]; then
    echo "Error: Could not extract record ID from input: $INPUT"
    echo "Please provide a record number or valid Zenodo URL"
    exit 1
fi

# Construct the API URL
RECORD_URL="https://zenodo.org/api/records/$RECORD_ID"

# Function to check if a file is compressed
is_compressed_file() {
    local filename="$1"
    case "$filename" in
        *.zip|*.tar.gz|*.tgz|*.tar.bz2|*.tbz2|*.tar.xz|*.txz|*.tar|*.gz|*.bz2|*.xz|*.7z|*.rar)
            return 0
            ;;
        *)
            return 1
            ;;
    esac
}

# Function to extract compressed files recursively
extract_file_recursive() {
    local filepath="$1"
    local filename="$2"
    local depth="${3:-0}"
    local max_depth=10  # Prevent infinite recursion
    
    if [ "$depth" -gt "$max_depth" ]; then
        echo "Maximum extraction depth ($max_depth) reached for $filename, stopping"
        return
    fi
    
    # Get file extension and base name
    local basename="${filename%.*}"
    local extension="${filename##*.}"
    
    # Handle compound extensions like .tar.gz
    if [[ "$filename" == *.tar.gz ]] || [[ "$filename" == *.tgz ]]; then
        basename="${filename%.tar.gz}"
        basename="${basename%.tgz}"
        extension="tar.gz"
    elif [[ "$filename" == *.tar.bz2 ]] || [[ "$filename" == *.tbz2 ]]; then
        basename="${filename%.tar.bz2}"
        basename="${basename%.tbz2}"
        extension="tar.bz2"
    elif [[ "$filename" == *.tar.xz ]] || [[ "$filename" == *.txz ]]; then
        basename="${filename%.tar.xz}"
        basename="${basename%.txz}"
        extension="tar.xz"
    fi
    
    # Extract in the same directory as the compressed file, not globally
    local file_dir=$(dirname "$filepath")
    local extract_dir="$file_dir/$basename"
    
    # Check if already extracted
    if [ -d "$extract_dir" ]; then
        echo "File $filename already extracted to $extract_dir"
        # Still check for nested compressed files
        extract_nested_files "$extract_dir" "$((depth + 1))"
        return
    fi
    
    echo "Extracting $filename (depth: $depth)..."
    mkdir -p "$extract_dir"
    
    local extraction_success=false
    
    case "$extension" in
        zip)
            if command -v unzip &> /dev/null; then
                if unzip -q "$filepath" -d "$extract_dir"; then
                    echo "Extracted $filename to $extract_dir"
                    extraction_success=true
                fi
            else
                echo "unzip not found, skipping extraction of $filename"
            fi
            ;;
        tar.gz|tgz)
            if tar -xzf "$filepath" -C "$extract_dir"; then
                echo "Extracted $filename to $extract_dir"
                extraction_success=true
            fi
            ;;
        tar.bz2|tbz2)
            if tar -xjf "$filepath" -C "$extract_dir"; then
                echo "Extracted $filename to $extract_dir"
                extraction_success=true
            fi
            ;;
        tar.xz|txz)
            if tar -xJf "$filepath" -C "$extract_dir"; then
                echo "Extracted $filename to $extract_dir"
                extraction_success=true
            fi
            ;;
        tar)
            if tar -xf "$filepath" -C "$extract_dir"; then
                echo "Extracted $filename to $extract_dir"
                extraction_success=true
            fi
            ;;
        gz)
            if command -v gunzip &> /dev/null; then
                local file_dir=$(dirname "$filepath")
                local output_path="$file_dir/$basename"
                
                # Check if output path already exists as directory
                if [ -d "$output_path" ]; then
                    echo "Skipping extraction of $filename - output path $output_path already exists as directory"
                else
                    if gunzip -c "$filepath" > "$output_path"; then
                        echo "Extracted $filename to $output_path"
                        extraction_success=true
                    fi
                fi
            else
                echo "gunzip not found, skipping extraction of $filename"
            fi
            # Remove the empty extract_dir since we extracted directly to parent
            rmdir "$extract_dir" 2>/dev/null
            ;;
        bz2)
            if command -v bunzip2 &> /dev/null; then
                local file_dir=$(dirname "$filepath")
                local output_path="$file_dir/$basename"
                
                # Check if output path already exists as directory
                if [ -d "$output_path" ]; then
                    echo "Skipping extraction of $filename - output path $output_path already exists as directory"
                else
                    if bunzip2 -c "$filepath" > "$output_path"; then
                        echo "Extracted $filename to $output_path"
                        extraction_success=true
                    fi
                fi
            else
                echo "bunzip2 not found, skipping extraction of $filename"
            fi
            # Remove the empty extract_dir since we extracted directly to parent
            rmdir "$extract_dir" 2>/dev/null
            ;;
        xz)
            if command -v xz &> /dev/null; then
                local file_dir=$(dirname "$filepath")
                local output_path="$file_dir/$basename"
                
                # Check if output path already exists as directory
                if [ -d "$output_path" ]; then
                    echo "Skipping extraction of $filename - output path $output_path already exists as directory"
                else
                    if xz -dc "$filepath" > "$output_path"; then
                        echo "Extracted $filename to $output_path"
                        extraction_success=true
                    fi
                fi
            else
                echo "xz not found, skipping extraction of $filename"
            fi
            # Remove the empty extract_dir since we extracted directly to parent
            rmdir "$extract_dir" 2>/dev/null
            ;;
        7z)
            if command -v 7z &> /dev/null; then
                if 7z x "$filepath" -o"$extract_dir" >/dev/null; then
                    echo "Extracted $filename to $extract_dir"
                    extraction_success=true
                fi
            else
                echo "7z not found, skipping extraction of $filename"
            fi
            ;;
        rar)
            if command -v unrar &> /dev/null; then
                if unrar x "$filepath" "$extract_dir/" >/dev/null; then
                    echo "Extracted $filename to $extract_dir"
                    extraction_success=true
                fi
            else
                echo "unrar not found, skipping extraction of $filename"
            fi
            ;;
        *)
            echo "Unknown compression format for $filename, skipping extraction"
            rmdir "$extract_dir" 2>/dev/null  # Remove empty directory
            ;;
    esac
    
    # If extraction was successful, look for nested compressed files and remove the compressed file
    if [ "$extraction_success" = true ]; then
        extract_nested_files "$extract_dir" "$((depth + 1))"
        
        # Remove the compressed file after successful extraction
        if rm "$filepath" 2>/dev/null; then
            echo "Removed compressed file: $filename"
        else
            echo "❌ Failed to remove compressed file: $filename"
        fi
    fi
}

# Function to find and extract nested compressed files
extract_nested_files() {
    local search_dir="$1"
    local depth="$2"
    
    echo "Searching for nested compressed files in $search_dir (depth: $depth)..."
    
    # Find all compressed files in the directory
    find "$search_dir" -type f \( -name "*.zip" -o -name "*.tar.gz" -o -name "*.tgz" -o -name "*.tar.bz2" -o -name "*.tbz2" -o -name "*.tar.xz" -o -name "*.txz" -o -name "*.tar" -o -name "*.gz" -o -name "*.bz2" -o -name "*.xz" -o -name "*.7z" -o -name "*.rar" \) | while read -r compressed_file; do
        local nested_filename=$(basename "$compressed_file")
        echo "Found nested compressed file: $nested_filename"
        extract_file_recursive "$compressed_file" "$nested_filename" "$depth"
    done
}

# Wrapper function for backward compatibility
extract_file() {
    extract_file_recursive "$1" "$2" 0
}

echo "Processing Zenodo record ID: $RECORD_ID"

# Create directory structure
RECORD_DIR="data/zenodo/$RECORD_ID"
mkdir -p "$RECORD_DIR/papers"
mkdir -p "$RECORD_DIR/data"

# Download the JSON record
echo "Downloading Zenodo record..."
curl -s "$RECORD_URL" -o "$RECORD_DIR/record.json"

if [ ! -s "$RECORD_DIR/record.json" ]; then
    echo "Error: Failed to download record or record is empty"
    exit 1
fi

echo "Record saved to: $RECORD_DIR/record.json"

# Download data files from the record
echo "Downloading data files..."
echo "filename,size_bytes,size_gb,download_status" > "$RECORD_DIR/files.csv"

# Extract files information using jq and process each file
jq -r '.files[] | "\(.key)|\(.size)|\(.links.self)"' "$RECORD_DIR/record.json" | while IFS='|' read -r filename size download_url; do
    # Convert size to GB for comparison
    size_gb=$(echo "scale=2; $size / 1024 / 1024 / 1024" | bc -l)
    
    echo "Found file: $filename (${size_gb} GB)"
    
    # Check if file already exists
    if [ -f "$RECORD_DIR/data/$filename" ]; then
        echo "File $filename already downloaded, skipping"
        echo "$filename,$size,$size_gb,already_downloaded" >> "$RECORD_DIR/files.csv"
        
        # Try to extract if it's a compressed file
        if is_compressed_file "$filename"; then
            if extract_file "$RECORD_DIR/data/$filename" "$filename"; then
                # Remove the top-level compressed file after successful extraction
                if rm "$RECORD_DIR/data/$filename" 2>/dev/null; then
                    echo "Removed top-level compressed file: $filename"
                else
                    echo "❌ Failed to remove top-level compressed file: $filename"
                fi
            fi
        fi
        continue
    fi
    
    # Check if file is larger than 5GB
    if (( $(echo "$size_gb > 5" | bc -l) )); then
        echo "Ignoring $filename - file too large (${size_gb} GB > 5 GB)"
        echo "$filename,$size,$size_gb,ignored_too_large" >> "$RECORD_DIR/files.csv"
    else
        echo "Downloading $filename..."
        if aria2c -x 16 -s 16 -d "$RECORD_DIR/data" -o "$filename" "$download_url" 2>/dev/null; then
            echo "Successfully downloaded: $filename"
            echo "$filename,$size,$size_gb,downloaded" >> "$RECORD_DIR/files.csv"
            
            # Try to extract the downloaded file if it's compressed
            if is_compressed_file "$filename"; then
                if extract_file "$RECORD_DIR/data/$filename" "$filename"; then
                    # Remove the top-level compressed file after successful extraction
                    if rm "$RECORD_DIR/data/$filename" 2>/dev/null; then
                        echo "Removed top-level compressed file: $filename"
                    else
                        echo "❌ Failed to remove top-level compressed file: $filename"
                    fi
                fi
            fi
        else
            echo "Failed to download: $filename"
            echo "$filename,$size,$size_gb,failed" >> "$RECORD_DIR/files.csv"
        fi
    fi
done

# Clean up __MACOS directories and metadata files that may have been created during extraction
echo "Cleaning up __MACOS directories and metadata files..."
find "$RECORD_DIR" -type d -name "__MACOS" -exec rm -rf {} + 2>/dev/null || true
find "$RECORD_DIR" -type d -name "__MACOSX" -exec rm -rf {} + 2>/dev/null || true
find "$RECORD_DIR" -type f -name "._*" -delete 2>/dev/null || true
find "$RECORD_DIR" -type f -name ".DS_Store" -delete 2>/dev/null || true
echo "Cleanup completed"

# Use llmcli to extract paper links
echo "Extracting paper links using llmcli..."
JSON_CONTENT=$(cat "$RECORD_DIR/record.json")
PROMPT="Please analyze this Zenodo record JSON and extract all DOI links that appear to be associated with research papers for this dataset. Look in fields like 'related_identifiers', 'references', 'description', etc. For each DOI found, provide:
1. The DOI URL
2. The JSON path where it was found (using jq-style notation like .related_identifiers[0].identifier)
3. A brief description of why this appears to be a paper DOI

Format your response as a simple list, one DOI per line in this format:
DOI_URL|JSON_PATH|DESCRIPTION

Only include DOIs that clearly appear to be research papers, not datasets or other resources.

Here is the JSON data:
$JSON_CONTENT"

LINKS_OUTPUT=$(llmcli --model sonnet -p "$PROMPT" --system "You are a helpful assistant that extracts structured information from JSON data.")

echo "LLM response:"
echo "$LINKS_OUTPUT"

# Create CSV header
echo "doi,json_path,description,downloaded_file" > "$RECORD_DIR/links.csv"

# Process each link
echo "$LINKS_OUTPUT" | while IFS='|' read -r doi_url json_path description; do
    # Skip empty lines or lines that don't match the expected format
    if [ -z "$doi_url" ] || [[ "$doi_url" != http* ]]; then
        continue
    fi
    
    echo "Processing DOI: $doi_url"
    
    # Generate filename from DOI
    FILENAME=$(echo "$doi_url" | sed 's|https\?://||g' | sed 's|/|_|g' | sed 's/[^a-zA-Z0-9._-]/_/g')
    FULL_PATH="$RECORD_DIR/papers/${FILENAME}.pdf"
    
    # Try to download with Playwright
    echo "Attempting to download paper: $doi_url"
    
    if command -v playwright &> /dev/null; then
        # Use Playwright to download the paper
        if playwright pdf "$doi_url" "$FULL_PATH" 2>/dev/null; then
            echo "Successfully downloaded: $FULL_PATH"
            DOWNLOADED_FILE="${FILENAME}.pdf"
        else
            echo "Failed to download: $doi_url"
            DOWNLOADED_FILE="None"
        fi
    else
        echo "Playwright not found, skipping download"
        DOWNLOADED_FILE="None"
    fi
    
    # Add to CSV (escape commas in description)
    ESCAPED_DESC=$(echo "$description" | sed 's/,/;/g')
    echo "$doi_url,$json_path,$ESCAPED_DESC,$DOWNLOADED_FILE" >> "$RECORD_DIR/links.csv"
done

echo "Process completed!"
echo "Record directory: $RECORD_DIR"
echo "Data files summary: $RECORD_DIR/files.csv"
echo "Links summary: $RECORD_DIR/links.csv"
echo "Papers directory: $RECORD_DIR/papers"

# Show summary
if [ -f "$RECORD_DIR/files.csv" ]; then
    TOTAL_FILES=$(tail -n +2 "$RECORD_DIR/files.csv" | wc -l)
    DOWNLOADED_FILES=$(tail -n +2 "$RECORD_DIR/files.csv" | grep ",downloaded$" | wc -l)
    IGNORED_FILES=$(tail -n +2 "$RECORD_DIR/files.csv" | grep ",ignored_too_large$" | wc -l)
    echo "Data files: Found $TOTAL_FILES files, downloaded $DOWNLOADED_FILES, ignored $IGNORED_FILES (too large)"
fi

if [ -f "$RECORD_DIR/links.csv" ]; then
    TOTAL_LINKS=$(tail -n +2 "$RECORD_DIR/links.csv" | wc -l)
    DOWNLOADED_COUNT=$(tail -n +2 "$RECORD_DIR/links.csv" | grep -v ",None$" | wc -l)
    echo "Paper links: Found $TOTAL_LINKS paper links, successfully downloaded $DOWNLOADED_COUNT papers"
fi
