#!/bin/bash

# Check if filename is provided
if [ $# -eq 0 ]; then
    echo "Usage: $0 <json_file>"
    echo "Example: $0 a/r.json"
    exit 1
fi

JSON_FILE="$1"
LOG_FILE="zenodo_evaluation_log.md"

# Check if file exists
if [ ! -f "$JSON_FILE" ]; then
    echo "Error: File '$JSON_FILE' not found"
    exit 1
fi

# Check if llmcli is available
if ! command -v llmcli &> /dev/null; then
    echo "Error: llmcli command not found"
    exit 1
fi

# Check if jq is available
if ! command -v jq &> /dev/null; then
    echo "Error: jq command not found"
    exit 1
fi

# Initialize log file
echo "# Zenodo Record Evaluation Log" > "$LOG_FILE"
echo "" >> "$LOG_FILE"
echo "Generated on: $(date)" >> "$LOG_FILE"
echo "" >> "$LOG_FILE"

# Get the number of hits
TOTAL_HITS=$(jq '.hits.hits | length' "$JSON_FILE")

if [ "$TOTAL_HITS" -eq 0 ]; then
    echo "No hits found in the JSON file"
    exit 1
fi

echo "Processing $TOTAL_HITS records..." >&2

# Process each hit
for i in $(seq 0 $((TOTAL_HITS - 1))); do
    echo "" >&2
    echo "Processing record $((i + 1))/$TOTAL_HITS..." >&2
    
    # Extract the record
    RECORD=$(jq ".hits.hits[$i]" "$JSON_FILE")
    
    # Get zenodo link and title
    ZENODO_LINK=$(echo "$RECORD" | jq -r '.links.self // "No link"')
    TITLE=$(echo "$RECORD" | jq -r '.metadata.title // "No title"')
    
    echo "Title: ${TITLE:0:100}..." >&2
    
    # Create the prompt
    PROMPT="I want Zenodo records for single-cell RNA-seq which make it possible to compare pre- and post- perturbation (or control vs perturbation) (with any perturbation such as drug, small RNA, CRISPR, etc) gene expression profiles. Do you think the following record should certainly be shortlisted? (yes,no). Please look at the description, files, etc. Note that false negatives are tolerable now. Please make sure to mark your final answer in \boxed{yes|no}.

Record data:
$RECORD"
    
    # Send to llmcli
    echo "Sending to llmcli..." >&2
    RESPONSE=$(llmcli --model sonnet -p "$PROMPT" 2>&1)
    
    if [ $? -eq 0 ]; then
        # Extract verdict from response (look for \boxed{yes} or \boxed{no})
        BOXED_CONTENT=$(echo "$RESPONSE" | grep -o '\\boxed{[^}]*}' | sed 's/\\boxed{\([^}]*\)}/\1/' | tail -1)
        
        # Check if the boxed content contains yes or no (case insensitive)
        if echo "$BOXED_CONTENT" | grep -qi "yes"; then
            VERDICT="yes"
        elif echo "$BOXED_CONTENT" | grep -qi "no"; then
            VERDICT="no"
        else
            # Fallback: look for yes/no anywhere in the response
            if echo "$RESPONSE" | grep -qi "\\boxed.*yes"; then
                VERDICT="yes"
            elif echo "$RESPONSE" | grep -qi "\\boxed.*no"; then
                VERDICT="no"
            else
                VERDICT="unclear"
            fi
        fi
        
        # Output to stdout in requested format
        echo "$ZENODO_LINK:$VERDICT"
        
        # Log to markdown file
        echo "## Record $((i + 1))" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "**Zenodo Link:** $ZENODO_LINK" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "**Title:** $TITLE" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "**Verdict:** $VERDICT" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "**Full Response:**" >> "$LOG_FILE"
        echo '```' >> "$LOG_FILE"
        echo "$RESPONSE" >> "$LOG_FILE"
        echo '```' >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "---" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        
        echo "Response received for record $((i + 1))" >&2
    else
        echo "Error getting response for record $((i + 1)): $RESPONSE" >&2
        echo "$ZENODO_LINK:error"
        
        # Log error to markdown file
        echo "## Record $((i + 1)) - ERROR" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "**Zenodo Link:** $ZENODO_LINK" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "**Title:** $TITLE" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "**Error:** $RESPONSE" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
        echo "---" >> "$LOG_FILE"
        echo "" >> "$LOG_FILE"
    fi
    
    # Optional: add a small delay to avoid overwhelming the API
    sleep 1
done

echo "" >&2
echo "Processing complete. Log saved to $LOG_FILE" >&2
